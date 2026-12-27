import pandas

squirrel_data = pandas.read_csv("./incoming_data/2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
fur_color_data_series = squirrel_data["Primary Fur Color"]

gray_squirrel_count = len(squirrel_data[fur_color_data_series == "Gray"])
red_squirrel_count = len(squirrel_data[fur_color_data_series == "Cinnamon"])
black_squirrel_count = len(squirrel_data[fur_color_data_series == "Black"])

squirrel_count_dict = {
    "Color": ["gray", "cinnamon", "black"],
    "Count": [gray_squirrel_count, red_squirrel_count, black_squirrel_count]
}
squirrel_count_df = pandas.DataFrame(squirrel_count_dict)
squirrel_count_df.to_csv("./outgoing_data/squirrel_count_by_color.csv")