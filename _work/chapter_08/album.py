# write a function called make_album() that builds a dictionary
def make_album(artist_name, album_title, number_of_songs=None):

    d = {"artist": artist_name, "album title": album_title}
    if number_of_songs:
        d["number_of_songs"] = number_of_songs
    return d

    # if number_of_songs == None:
    #     return {"name": artist_name, "title": album_title}
    # else:
    #     return {"name": artist_name, "title": album_title, "songs": number_of_songs}


# use this function to make three dictionaries representing different albums
d1 = make_album("Kanye", "Graduation", 10)
d2 = make_album("beatles", "Abbey Road")
d3 = make_album("gypsy king", "greatest hits")
# print these dictionaries to show you are storing correctly
print(d1, d2, d3, sep="\n")


while True:
    artist = input("what is the artists name")
    title = input("what is the title of the album")
    songs = int(input("how many songs in the album"))

    album = make_album(artist, title, songs)

    print(album)
    if input("type 'q' to quit") == "q":
        break
