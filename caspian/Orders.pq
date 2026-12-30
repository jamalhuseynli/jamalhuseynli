let
 Source = Csv.Document(File.Contents("C:\Caspian\Orders.csv"),[Delimiter=",", Encoding=65001]),
 Headers = Table.PromoteHeaders(Source),
 Typed = Table.TransformColumnTypes(Headers,{{"OrderID",Int64.Type},{"OrderDate",type date},{"Units",Int64.Type},{"Returned",Int64.Type},{"Price",Currency.Type},{"DiscountPct",Int64.Type},{"COGS",Currency.Type},{"Expenses",Currency.Type},{"NetSales",Currency.Type},{"Contribution",Currency.Type}},"en-US"),
 Year = Table.AddColumn(Typed,"Year",each Date.Year([OrderDate]),Int64.Type),
 Month = Table.AddColumn(Year,"Month",each Date.Month([OrderDate]),Int64.Type)
in Month
