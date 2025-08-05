def match_word(words):
    ctr=0
    gui=[]
    for word in words:
        if len(word)>2 and word[0] == word[-1]:
            ctr += 1
            gui.append(word)
    print(gui)
    return (ctr)
print(match_word(["afa","dfs","smc","brb"]))