

name = "Qi"
city = "New York"
print(f"{name} lives in {city}")

track = "  Shape of You  "
# Expected: SHAPE OF YOU (with spaces), shape of you, and the length

track_upper = track.upper()
track_lower = track.lower()
track_len = len(track) 

print(track_upper)
print(track_lower)
print(track_len)

track_replace = track.strip().replace("You", "Me" )
print(track_replace)


word = "Spotify"
# Print: the first 4 letters, the last 3 letters, and the whole word reversed
# Expected: Spot, ify, yfitopS

print(word[:4])
print(word[-3:])
print(word[::-1])

email = "qi.zhang@example.com"
# Print True/False: does the email contain "@"?
# Print True/False: does it end with ".com"?
# Print the index where "@" first appears

print("@" in email)

print(email.endswith(".com"))

print(email.index("@"))

log_line = "  2026-11-30 | user_42 | PLAY | track_a  "

log_line_temp = log_line.strip()

parts = log_line_temp.split("|")

parts_date = parts[0].strip()
parts_user = parts[1].strip()
parts_action = parts[2].strip().lower() + "ed"
parts_track = parts[3].strip()

print(f"User {parts_user} {parts_action} {parts_track} on {parts_date}")