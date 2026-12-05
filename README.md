# AutoMatch

## The Plan

AutoMatch will help used-car buyers decide which makes, models, and model years to consider. I will ask my friend, an Instacart driver who regularly looks for cars and is outside both Babson and this course, to test the app.

Users can describe any vehicle preferences in their own words, such as budget, brand, body type, model year, or mileage. AutoMatch will recommend suitable models and years and display their average asking prices and mileage in a table and comparison chart.

My Python script will load the free public Parquet file from the [USA Used Car Market dataset](https://huggingface.co/datasets/KTHESAT/usa-used-car-market-cars-com), published by KTHESAT using Cars.com listing data. I will use its 2026 used-car records to support model comparisons.

I will design two database tables. The vehicle_models table will store brands and models, and the listings table will store the real market records, including model year, asking price, mileage, and body type, etc. SQL will join them through model_id and summarize relevant records by make, model, and year.

The AI step will use the provided OpenRouter key to extract the preferences users actually mention. Unspecified preferences will remain unrestricted. Python will validate the extracted conditions before passing them to SQL as parameters, allowing users to explore suitable models through ordinary language.


## How to use it

AutoMatch is currently under development. Once the app is available, enter your budget and any vehicle preferences (preferred brands, body type, model year, or mileage, etc.) in a sentence. 

AutoMatch will suggest matching models and years, with average asking prices and mileage, presented in a table and comparison chart.

The results will give you an idea about what car you should consider and offer a more specific direction for your market research.