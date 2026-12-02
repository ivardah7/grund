def get_temperatures () :
    scores = []

    for i in range(5):
        score=int(input("Skriv resultat:"))
        scores.append(score)

    average = sum(scores) / len(scores)

    return scores   