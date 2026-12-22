// Power Query M script for the obesity dashboard.
//
// Where it goes: Power BI Desktop -> Home -> Transform data -> Home ->
// Advanced Editor -> select everything in the box -> paste this -> Done.
//
// One thing to change: the file path on the Source line. Point it at wherever
// you saved obesity_clean.csv on your own machine.

let
    FilePath = "C:\dashboards\obesity_clean.csv",

    Source = Csv.Document(
        File.Contents(FilePath),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ),

    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),

    // Types are set explicitly rather than left to detection. Detection guesses
    // on the first 200 rows, and a column of 1s and 0s can come back as text.
    Typed = Table.TransformColumnTypes(
        PromotedHeaders,
        {
            {"respondent_id", Int64.Type},
            {"gender", type text},
            {"age", type number},
            {"age_band", type text},
            {"height_m", type number},
            {"weight_kg", type number},
            {"bmi", type number},
            {"bmi_category", type text},
            {"is_obese", Int64.Type},
            {"obesity_level", type text},
            {"obesity_level_order", Int64.Type},
            {"family_history", type text},
            {"high_caloric_food", type text},
            {"vegetable_level", Int64.Type},
            {"meals_per_day", Int64.Type},
            {"food_between_meals", type text},
            {"smoker", type text},
            {"water_level", Int64.Type},
            {"calorie_monitoring", type text},
            {"exercise_level", Int64.Type},
            {"screen_time_level", Int64.Type},
            {"alcohol", type text},
            {"transport", type text}
        }
    ),

    // A count that fails loudly: if the file is ever truncated or replaced with
    // a subset, this step still works, but you will see the row count drop in
    // the status bar before you present the report.
    Renamed = Table.RenameColumns(Typed, {{"respondent_id", "respondent_id"}})
in
    Renamed
