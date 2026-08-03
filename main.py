"""
title: expense json extractor
date: 23/07/2026
description: This code was made to extract expense data present in a table in a vimwiki markdown file
and store it in json for further analysis. 
"""
import json

def extract_vim_tabs(file):
    
    tabs_list = []
    i = 0
    is_table = False

    with open(file, "r") as f:
        content = f.read()
        
    lines = content.split("\n")

    for line in lines:
        
    

        if (line.startswith("|") and line.endswith("|")):
            if is_table:
                tab = tab + '\n' + line
            else:
                tab = line
                i = lines.index(line)
                is_table = True
        else:
            if is_table:
                tabs_list.append(tab)
                is_table = False
        
    return(tabs_list)



def vim_tab_to_matrice(vimTab):
        
    matrTab = []
    lines = vimTab.split("\n")

    for line in lines:
         
        elements = line.split("|")
        elements = elements[1:-1]
    
        for element in elements:
            elements[elements.index(element)] = element.strip()
        
        matrTab.append(elements)
    
    matrTab.pop(1)

    return(matrTab)

def matrice_tab_to_json(matrTab):
    dictList = []
    headers = matrTab.pop(0)

    for row in matrTab:
        dictList.append(dict(zip(headers,row)))
    
    with open("budget.json", "w", encoding="utf-8") as file:
        # json.dump() prend l'objet Python et l'écrit dans le fichier
        json.dump(dictList, file, indent=4, ensure_ascii=False)


if __name__ == "__main__":
    vimTab = extract_vim_tabs("budjet.md")[0]
    matrTab = (vim_tab_to_matrice(vimTab))
    matrice_tab_to_json(matrTab)
