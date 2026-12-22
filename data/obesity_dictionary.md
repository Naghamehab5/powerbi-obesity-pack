# Column dictionary

One row per respondent in a survey of eating habits and physical condition. 2,111
rows, 23 columns, no blanks.

| Column | Type | Meaning |
|---|---|---|
| `respondent_id` | whole number | 1 to 2,111, assigned in the order of the file. Not a real person identifier. |
| `gender` | text | Female / Male |
| `age` | decimal | years, 14 to 61 |
| `age_band` | text | `1. under 18`, `2. 18-24`, `3. 25-34`, `4. 35-44`, `5. 45 and over`. The number prefix exists so it sorts in age order. |
| `height_m` | decimal | metres, 1.45 to 1.98 |
| `weight_kg` | decimal | kilograms, 39 to 173 |
| `bmi` | decimal | weight / height squared, 1 decimal place |
| `bmi_category` | text | WHO band from BMI: Underweight (<18.5), Normal (18.5-25), Overweight (25-30), Obese (30+) |
| `is_obese` | whole number | 1 if BMI >= 30, else 0. Precomputed so DAX does not repeat the rule. |
| `obesity_level` | text | the survey's own seven-class label: Insufficient weight, Normal weight, Overweight I, Overweight II, Obesity I, Obesity II, Obesity III |
| `obesity_level_order` | whole number | 1 to 7, for sorting `obesity_level` correctly |
| `family_history` | text | Yes / No - family history of overweight |
| `high_caloric_food` | text | Yes / No - frequent consumption of high-calorie food |
| `vegetable_level` | whole number | 1 to 3 - how often vegetables are eaten (1 low, 3 high) |
| `meals_per_day` | whole number | 1 to 4 - number of main meals |
| `food_between_meals` | text | No / Sometimes / Frequently / Always |
| `smoker` | text | Yes / No |
| `water_level` | whole number | 1 to 3 - daily water intake on the survey scale |
| `calorie_monitoring` | text | Yes / No - monitors calorie intake |
| `exercise_level` | whole number | 0 to 3 - physical activity on the survey scale (0 none, 3 high) |
| `screen_time_level` | whole number | 0 to 2 - time using tech devices on the survey scale |
| `alcohol` | text | No / Sometimes / Frequently / Always |
| `transport` | text | Automobile / Bike / Motorbike / Public transport / Walking |

## Three things to know before you chart any of this

1. **`obesity_level` is a BMI band.** Cross-tabulating it against `bmi_category`
   shows almost perfect alignment: 350 of the 351 "Obesity I" respondents are in
   the Obese BMI band. So a chart of level against BMI is circular. The
   interesting charts are the lifestyle columns against the level or the rate.
2. **The ordinal columns are survey scales, not measurements.** `water_level` is
   not litres and `exercise_level` is not days at the gym. They are 1-3 and 0-3
   answers. Averaging them is defensible; labelling them "litres" is not.
3. **The age curve is not monotonic.** Obesity runs 7% under 18, 69% at 25-34,
   then 18% at 45+. That shape is a property of how this dataset was generated,
   not a finding about ageing, and the report should say so rather than draw a
   trend line through it.
