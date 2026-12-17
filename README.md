# IvyPdf extraction example

This console program reads the included fictional four-page report in two ways:
Ivy follows a label to its neighboring value; Layout finds a table by its column header and reads a cell.
It also writes Markdown, structured JSON and a page image showing the detected blocks.

## Run it

You need .NET 8 or later. This project references IvyPdf.Layout 1.71.0 from NuGet.org, which restores its matching Ivy and reader dependencies. The application ZIP is a separate download; it does not install NuGet packages. If you are working from a source checkout, you can use the repository build option below.

```text
dotnet restore
dotnet run --no-restore -- sample.pdf output --verify
```

Expected result:

```json
{
  "revenue": "12,450,000.00 USD",
  "operatingMargin": "18.4%",
  "pageCount": 4
}
```

`output/` contains `result.json`, `report.md`, `report-body-only.md`, `layout.json`, `layout.png`,
`row.txt` and `bold-text.txt`. The full Markdown keeps all text. Compare the body-only export before
using that filter: repeated body text can also be classified as running headers or footers.
`--verify` checks the included fictional report; omit it when adapting the program to another PDF.
The sample deliberately requires the models, so missing model files or native dependencies are reported
instead of changing the analysis to engine-only mode. Keep `layout-models/` and restored runtime assets
with the built application.

The example declares Community for evaluation. Set `IVYPDF_LICENSE_STATUS` to the category applicable
to your production license. Categories have identical functionality and do not check your license.

For source-checkout validation, use `-p:IvyRepositoryRoot=/path/to/PdfParser` during restore/build.
That switches to a project reference without changing the example code. Never commit a private feed
credential into this project.

[Documentation](https://ivytools.net/faq.html) · [Agent guide](https://ivytools.net/agents.html)

The PDF is a fictional Northstar Components quarterly report. To recreate it, run `python create-sample.py` with ReportLab installed. The supplied PDF is ready to use; Python is not required to run the C# example.

[IvyTools website](https://ivytools.net/)
