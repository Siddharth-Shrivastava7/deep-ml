def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie 
    tot_score = []
    for mov in movies: 
        mov_score = sum([mov[ind] * taste[ind]  for ind in range(taste.shape[0])])
        tot_score.append(mov_score)
    return tot_score
