# ============================================================
# Python Exam: Anime Data (Jikan.json)
# Name: ______________________    Date: ______________
# ============================================================
# Keep Jikan.json in the same folder as this file.
# Write your code in the space under each question.
# Use print() so your output is visible.

import json

with open("Jikan.json", "r", encoding="utf-8") as f:
    data = json.load(f)

anime_list = data["data"]   # a list of 25 anime (each one is a dictionary)

# ------------------------------------------------------------
# Q1. Filtering and counting
# Print the title and score of every anime with a score
# greater than 9.0. Then print how many there were.
# ------------------------------------------------------------
# def show_items(anime_list):
#     good_stuff = 0
#     for item in anime_list:
#         if item["score"] > 9:
#             print(f"{item['title']}")
#             good_stuff += 1
#     print(f"{good_stuff} animes that have a rating above 9.00")
#
# show_items(anime_list)


# ------------------------------------------------------------
# Q2. Accumulator
# Calculate and print the average score of all the anime
# in the list. Round the answer to 2 decimal places.
# ------------------------------------------------------------
# def average(anime_list):
#     total = 0
#     for anime in anime_list:
#         total += anime["score"]
#     avg = total / len(anime_list)
#     print(round(avg,2))
# average(anime_list)
#


# ------------------------------------------------------------
# Q3. Finding the maximum
# Print the title and episode count of the anime that has the
# most episodes.
# Hint: look closely at the "episodes" values. Does every
# anime have a number?
# ------------------------------------------------------------
#
# def search_max(anime_list):
#     # for anime in anime_list:
#     #      ep_count = anime["episodes"]
#     #      print(ep_count)
#     # search_max(data['data'])
#     max_episodes = 0
#     max_title = []
#     for anime in anime_list:
#         ep_count = anime["episodes"]
#         try:
#             if ep_count > max_episodes:
#                 max_episodes = ep_count
#                 max_title = anime["title"]
#         except TypeError:
#                 continue
#     print(f"{max_title} has the most episodes with {max_episodes} episodes.")
# search_max(anime_list)



# ------------------------------------------------------------
# Each anime has a "genres" list. Each item in that list is a
# dictionary with a "name" key (for example, "Comedy").
# Print the title of every anime that has the genre "Comedy".
# ------------------------------------------------------------
def search_genres(anime_list):
    for animee in anime_list:
        for animeee in animee["genres"]:
            if animeee["name"] == "Comedy":
                print (animee["title"])
search_genres(anime_list)
