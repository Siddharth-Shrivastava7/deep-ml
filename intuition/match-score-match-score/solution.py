def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it 
    like_movie = 0 
    for i in range(len(movie)): 
        like_movie += movie[i] * taste[i]
    return like_movie    
