"""
title: expense json extractor
date: 23/07/2026
description: This code was made to extract expense data present in a table in a vimwiki markdown file
and store it in json for further analysis. 
"""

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



if __name__ == "__main__":
    vimTab = extract_vim_tabs("budjet.md")[0]
    print(vim_tab_to_matrice(vimTab))