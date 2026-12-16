# AutoMatch

## 1. The Plan

AutoMatch will help used-car buyers decide which makes, models, and model years to consider. I will ask my friend, an Instacart driver who regularly looks for cars and is outside both Babson and this course, to test the app.

Users can describe any vehicle preferences in their own words, such as budget, brand, body type, model year, or mileage. AutoMatch will recommend suitable models and years and display their average asking prices and mileage in a table and comparison chart.

My Python script will load the free public Parquet file from the [USA Used Car Market dataset](https://huggingface.co/datasets/KTHESAT/usa-used-car-market-cars-com), published by KTHESAT using Cars.com listing data. I will use its 2026 used-car records to support model comparisons.

I will design two database tables. The vehicle_models table will store brands and models, and the listings table will store the real market records, including model year, asking price, mileage, and body type, etc. SQL will join them through model_id and summarize relevant records by make, model, and year.

The AI step will use the provided OpenRouter key to extract the preferences users actually mention. Unspecified preferences will remain unrestricted. Python will validate the extracted conditions before passing them to SQL as parameters, allowing users to explore suitable models through ordinary language.

## 2. How to use it

[Open AutoMatch](https://auto-match-6thz.onrender.com/)

Describe the used car you are looking for in your own words.
You can include your budget, preferred brands, specific model,
body type, model year or year range, and maximum mileage.

AutoMatch will suggest matching models and years, with average asking prices and mileage, presented in a table and comparison chart.

The results will give you an idea about what car you should consider and offer a more specific direction for your market research.

If you specify a budget, you can also adjust the budget slider to explore additional options.

## 3. The person who tried it

I asked my friend, an Instacart driver outside Babson who
frequently researches used cars, to try AutoMatch.

He had recently purchased a car and wanted to know whether
he had paid a reasonable price. He used AutoMatch to compare
his purchase price with the average asking prices of similar
vehicles.

He liked the app and found it useful for evaluating his
recent purchase and researching future vehicle options.

## 4. How I know these numbers are right

The dataset was downloaded on December 5, 2026, from
[KTHESAT's USA Used Car Market dataset](https://huggingface.co/datasets/KTHESAT/usa-used-car-market-cars-com).
It contains Cars.com listings collected on October 17, 2026.

AutoMatch automatically verifies the first matching vehicle
model and year in the original search order.

SQL counts the matching listings and calculates their
average asking price and mileage.

For the same make, model and year, a Python loop applies
the remaining search filters to the cleaned Parquet data,
adds the prices and mileage, and calculates both averages
independently.

The verification passes when both methods produce the same
record count, rounded average asking price and rounded
average mileage.

The verification runs in the marimo notebook in edit mode.
The results are displayed in an expandable section for
review without cluttering the public user interface.

[View the verification code](https://github.com/Victorwang08/auto-match/blob/main/app.py#L790-L851)

## 5. Your SQL join and your AI step

### SQL Join

My database contains two tables. The vehicle_models table
stores 1,727 unique make and model combinations, while the
listings table contains 850,669 cleaned used-car listings.

I joined these tables using model_id so that each listing
can be associated with its vehicle make and model.

The SQL query applies the user's preferences and groups
the matching listings by make, model, and model year.
It calculates the average asking price and mileage
for each group.

I verified that the join preserved all 850,669 listings
without introducing duplicate listing IDs.

[View the SQL query](https://github.com/Victorwang08/auto-match/blob/main/app.py#L468-L525)

### AI Step

AutoMatch uses an AI model through OpenRouter to extract
vehicle preferences from a user's natural language request.

The model identifies preferred brands, a specific vehicle
model, body type, model year or year range, maximum price,
and maximum mileage. Unspecified preferences remain
unrestricted.

Python validates the extracted values against the database
and checks numerical limits before passing them to SQL
as parameters. The app also warns users when a requested
preference, such as color, is unsupported.

This allows users to describe their needs naturally without
completing a detailed search form.

All price and mileage calculations come from the database.

[View the AI step](https://github.com/Victorwang08/auto-match/blob/4f13b01ef45917443a5c64fb805039139a8e3ddd/app.py#L102-L232)

[View the validation code](https://github.com/Victorwang08/auto-match/blob/4f13b01ef45917443a5c64fb805039139a8e3ddd/app.py#L235-L391)

## 6. The verification question

The AI-generated SQL query originally used LIMIT 10 to
display the ten most affordable matching model-year
combinations. When I added the budget comparison feature,
I realized that comparing only those ten results could
produce misleading conclusions.

I removed LIMIT 10 from the SQL query and kept the full
results for comparison. I then used Python slicing to
display only the first ten results in the main table.

For BMW sedans from 2021 or newer, a $35,000 budget
returned 42 model-year combinations, while a $40,000
budget returned 53.

Comparing only the first ten results identified one
apparent addition, while comparing the complete results
identified 11 genuinely additional options.

[Original SQL query](https://github.com/Victorwang08/auto-match/blob/6ecd70be4c578f03ec82934d8c3b20218986a8a9/app.py#L318)

[Commit containing the correction](https://github.com/Victorwang08/auto-match/commit/62f2256b238d4b0b4641c42f5a64e9660c7615d8)

## 7. Going further

I added an interactive budget comparison feature to help
buyers decide whether increasing their budget would give
them meaningful additional choices.

Users can increase their original budget by $1,000 to
$10,000 while keeping their other preferences unchanged.

The application runs the query again with the increased
budget and compares the complete sets of matching vehicle
models and years. It displays the number of additional
options and a separate table showing those newly accessible
models, their average asking prices, and their average mileage.

For example, increasing the budget from $35,000 to $40,000
for BMW sedans from 2021 or newer increased the number of
matching model-year combinations from 42 to 53.

This feature helps users evaluate whether expanding their
budget is worthwhile before continuing their vehicle research.

[View the budget comparison code](https://github.com/Victorwang08/auto-match/blob/4f13b01ef45917443a5c64fb805039139a8e3ddd/app.py#L642-L774)