using System.Text.Json;
using IvyPdf;
using IvyPdf.Layout;

// Community covers this evaluation example. Select the applicable category for production.
var category = Environment.GetEnvironmentVariable("IVYPDF_LICENSE_STATUS") ?? "Community";
License.SetStatus(Enum.Parse<LicenseStatus>(category, ignoreCase: true));

string input = args.Length > 0 ? args[0] : Path.Combine(AppContext.BaseDirectory, "sample.pdf");
string output = args.Length > 1 ? args[1] : "output";
bool verify = args.Contains("--verify");
Directory.CreateDirectory(output);

using var document = IvyDocumentReader.ReadPdf(input, new PdfReadOptions { RenderPdf = true });
var p = new PdfParser(document);

// Ivy: follow a row label to the value printed beside it.
string revenue = p.Reset()
    .Find("Cloud services")
    .Right()
    .Text;

// Layout: recognize the table, then address a cell by column and row labels.
p.BuildLayout(new LayoutOptions { RequireModels = true });
string? margin = p.Reset()
    .FindHeading("Business performance")
    .FindTable("Operating margin")
    .CurrentTable()
    .Lookup("Operating margin", "Cloud services");

p.Reset();
string markdown = p.ToMarkdown();
p.FilterBody();
string bodyOnly = p.ToMarkdown();
File.WriteAllText(Path.Combine(output, "report-body-only.md"), bodyOnly);
File.WriteAllText(Path.Combine(output, "report.md"), markdown);
File.WriteAllText(Path.Combine(output, "layout.json"), p.Layout().ToJson());
p.SaveLayoutPng(Path.Combine(output, "layout.png"), page: 1,
    options: new LayoutImageOptions { Scale = 1.5f });

// A coordinate window can be derived from a label rather than hard-coded for a page.
var label = p.Reset().Find("Cloud services").Token;
string row = p.FilterWindow(label.X, label.Y, (float)p.GetPageWidth(label.Page), label.Y + label.Height)
    .ExtractText();
File.WriteAllText(Path.Combine(output, "row.txt"), row);
string boldText = p.Reset().Filter(t => t.Bold).ExtractText();
File.WriteAllText(Path.Combine(output, "bold-text.txt"), boldText);

// Outside the table: route to the cash-flow section and follow the label.
string cashFlow = p.Reset()
    .FindHeading("Cash flow summary")
    .Find("Operating cash flow")
    .Right()
    .Text;

var result = new { revenue, operatingMargin = margin, pageCount = p.Layout().PageCount };
File.WriteAllText(Path.Combine(output, "result.json"), JsonSerializer.Serialize(result, new JsonSerializerOptions { WriteIndented = true }));
if (verify && (cashFlow != "2,180,000.00 USD" || revenue != "12,450,000.00 USD" || margin != "18.4%" || result.pageCount != 4 || !row.Contains("12,450,000.00 USD") || !boldText.Contains("Business performance") || !markdown.Contains("Review summary")))
    throw new InvalidOperationException("The included sample did not produce its expected values. Inspect result.json and layout.png.");

Console.WriteLine(JsonSerializer.Serialize(result));
