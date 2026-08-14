


def parse_ratings(data: str) -> list:
    """Turn 'Title:rating, Title:rating, ...' into [(title, rating), ...]."""
    ratings = []
    for entry in data.split(","):
        entry = entry.strip()
        if not entry:
            continue
        title, rating = entry.split(":")
        ratings.append((title.strip(), int(rating.strip())))
    return ratings


def average_rating(ratings: list, title: str) -> float:
    """Average rating of one movie, rounded to 1 decimal. 0.0 if unknown."""
    scores = [score for t, score in ratings if t == title]
    if not scores:
        return 0.0
    return round(sum(scores) / len(scores), 1)


def best_movie(ratings: list) -> str:
    """Title with the highest average rating."""
    titles = {t for t, _ in ratings}
    return max(titles, key=lambda t: average_rating(ratings, t))


def rating_counts(ratings: list) -> dict:
    """How many ratings each movie received."""
    counts = {}
    for t, _ in ratings:
        counts[t] = counts.get(t, 0) + 1
    return counts


# Demo

if __name__ == "__main__":
    data = "Dune:8, Dune:9, Barbie:7, Dune:10, Barbie:9, Oppenheimer:9, Barbie:6"

    ratings = parse_ratings(data)
    print("Parsed ratings:", ratings)

    print("Average Dune:", average_rating(ratings, "Dune"))
    print("Average Barbie:", average_rating(ratings, "Barbie"))
    print("Average Oppenheimer:", average_rating(ratings, "Oppenheimer"))
    print("Average Unknown Movie:", average_rating(ratings, "Interstellar"))

    print("Best movie:", best_movie(ratings))
    print("Rating counts:", rating_counts(ratings))

    # extra-whitespace robustness check
    messy = " Dune : 8 ,Barbie:7 ,  Dune:10"
    print("Parsed messy data:", parse_ratings(messy))