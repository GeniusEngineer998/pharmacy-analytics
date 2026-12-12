// Pharmacy Chain Analytics — Power Query (M) loaders
// In Power BI Desktop: Get Data > Text/CSV for each file in this folder,
// or paste each query below into a blank query and adjust the folder path.
// All data is SYNTHETIC (fictional pharmacy chain, 2025).

let
    Folder = "C:\pharmacy-analytics\powerbi\",
    LoadCsv = (name as text) =>
        Csv.Document(File.Contents(Folder & name),
            [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.None])
in
    LoadCsv
