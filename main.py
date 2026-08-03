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



def vim_tab_to_matrice(file):
    
    startLine = 0
    
    with open(file, "r") as f:
        content = f.read()
        
    lines = content.split("\n")

    for line in lines:
        if line.startswith("| Date"):
            startLine = lines.index(line)
    
    elements = lines[startLine].split("|")
    elements = elements[1:-1]
    
    for element in elements:
        elements[elements.index(element)] = element.strip()
    
    print(elements)



if __name__ == "__main__":
    print(extract_vim_tabs("budjet.md")[1])