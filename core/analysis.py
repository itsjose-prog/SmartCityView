import ee
import datetime

def initialize_ee():
    try:
        ee.Initialize(opt_url='https://earthengine-highvolume.googleapis.com')
        print("--- SUCCESS: Connected to Earth Engine (High Volume) ---")
    except:
        try:
            ee.Authenticate()
            ee.Initialize()
            print("--- SUCCESS: Authenticated and Connected ---")
        except Exception as e:
            print(f"--- FATAL ERROR: Could not connect to Google Earth Engine: {e} ---")

def get_analysis(lat, lon, mode='vegetation', year=2025):
    print(f"\n--- STARTING ANALYSIS: Mode={mode} | Year={year} ---")
    initialize_ee()
    
    # 1. SEARCH REGION (8km Buffer)
    region = ee.Geometry.Point([lon, lat]).buffer(8000)

    # Handle Dates
    current_year = int(year)
    past_year = current_year - 1
    print(f"--- COMPARING: {past_year} vs {current_year} ---")

    def add_indices(image):
        ndvi = image.normalizedDifference(['B8', 'B4']).rename('NDVI')
        ndbi = image.normalizedDifference(['B11', 'B8']).rename('NDBI')
        
        # NDWI = Normalized Difference Water Index (Green - NIR)
        # This is the industry standard for finding water.
        ndwi = image.normalizedDifference(['B3', 'B8']).rename('NDWI')

        bsi = image.expression(
            '((B11 + B4) - (B8 + B2)) / ((B11 + B4) + (B8 + B2))',
            {'B11': image.select('B11'), 'B4': image.select('B4'), 
             'B8': image.select('B8'), 'B2': image.select('B2')}
        ).rename('BSI')
        
        return image.addBands([ndvi, ndbi, bsi, ndwi])

    # 2. FETCH DATA
    before_img = (ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED')
                  .filterBounds(region)
                  .filterDate(f'{past_year}-01-01', f'{past_year}-12-30')
                  .sort('CLOUDY_PIXEL_PERCENTAGE')
                  .map(add_indices).median().clip(region))

    after_img = (ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED')
                 .filterBounds(region)
                 .filterDate(f'{current_year}-01-01', f'{current_year}-12-30')
                 .sort('CLOUDY_PIXEL_PERCENTAGE')
                 .map(add_indices).median().clip(region))

    # 3. MASKING (The Fix)
    # Define "Land": Pixels where Water Index is low (< 0.0)
    is_land = after_img.select('NDWI').lt(0.0)

    change_mask = None
    
    if mode == 'construction':
        # Logic: Concrete UP + Green DOWN + MUST BE LAND
        ndbi_up = after_img.select('NDBI').subtract(before_img.select('NDBI')).gt(0.01)
        ndvi_down = after_img.select('NDVI').subtract(before_img.select('NDVI')).lt(-0.01)
        # Apply the Land Mask
        change_mask = ndbi_up.And(ndvi_down).And(is_land)
        
    elif mode == 'vegetation':
        # Logic: Green dropped + MUST BE LAND
        was_green = before_img.select('NDVI').gt(0.2)
        lost_green = before_img.select('NDVI').subtract(after_img.select('NDVI')).gt(0.05)
        # Apply the Land Mask
        change_mask = was_green.And(lost_green).And(is_land)

    elif mode == 'dumping':
        # Logic: Brightness Spike + Not Soil + MUST BE LAND
        brightness_spike = after_img.select('B4').subtract(before_img.select('B4')).gt(300)
        not_soil = after_img.select('BSI').lt(0.25) 
        # Apply the Land Mask
        change_mask = brightness_spike.And(not_soil).And(is_land)

    # 4. EXTRACT POINTS
    locations = []
    try:
        print("--- PROCESSING: calculating vectors... ---")
        
        # Double the band for counting
        input_image = change_mask.addBands(change_mask)
        
        vectors = input_image.reduceToVectors(
            geometry=region,
            scale=20, 
            geometryType='centroid',
            eightConnected=False,
            labelProperty='zone',
            reducer=ee.Reducer.count(), 
            maxPixels=1e9 
        )
        
        features = vectors.sort('count', False).limit(50).getInfo()['features']
        print(f"--- SUCCESS: Found {len(features)} {mode} locations ---")
        
        for f in features:
            coords = f['geometry']['coordinates']
            pixel_count = f['properties']['count']
            area_sqm = pixel_count * 400 
            
            locations.append({
                'lat': coords[1], 
                'lon': coords[0],
                'area': area_sqm
            })
            
    except Exception as e:
        print(f"--- ERROR: {e} ---")

    return {'mode': mode, 'points': locations}