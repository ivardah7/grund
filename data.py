def collect_scores () :
    scores = []

    for i in range(5):
        score=int(input("Skriv resultat:"))
        scores.append(score)

    print("Resultat:", scores)
    print("Högsta:", max(scores))
    print("Lägsta:", min(scores))

    average = sum(scores) / len(scores)
    print("medelvärde", average)

    return scores   