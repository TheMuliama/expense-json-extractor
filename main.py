"""
title: expense json extractor
date: 23/07/2026
author: mlm
description: This code was made to extract expense data present in a table in a vimwiki markdown file
and store it in json for further analysis. 
"""

import json

def extract_vim_tabs(file:str) -> list[str]:
    """Extract vimiwiki tables from markdown vimwiki files. The tables are inside a list as strings.

    Args:
        file (str): The path of the file from which are extracted the tables.

    Returns:
        list[str]: A list of tables present in the file. Each table being a string.
    """
    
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


def vim_tab_to_matrix(vim_tab: str) -> list[list[str]]:
    """Transform a text bloc representing a Vimwiki table into a matrix (a list of rows).

    Args:
        vim_tab (str): The table as a string.

    Returns:
        list[list[str]]: A 2D matrix representing the table where each rows are cleaned.
    """

        
    matr_tab = []
    lines = vim_tab.split("\n")

    for line in lines:
         
        elements = line.split("|")
        elements = elements[1:-1]
    
        for element in elements:
            elements[elements.index(element)] = element.strip()
        
        matr_tab.append(elements)
    
    matr_tab.pop(1)

    return(matr_tab)

def matrix_tab_to_json(matr_tab: list[list[str]]) -> None:
    """Export a 2D matrix representing a Vimwiki table into a JSON file.

    Args:
        matr_tab (list[list[str]]): The table which will be converted into a json as a 2D matrix.
    """
    dict_list = []
    headers = matr_tab.pop(0)

    for row in matr_tab:
        dict_list.append(dict(zip(headers,row)))
    
    with open("budget.json", "w", encoding="utf-8") as file:
        # json.dump() prend l'objet Python et l'écrit dans le fichier
        json.dump(dict_list, file, indent=4, ensure_ascii=False)


if __name__ == "__main__":
    vim_tab = extract_vim_tabs("budjet.md")[0]
    matr_tab = (vim_tab_to_matrix(vim_tab))
    matrix_tab_to_json(matr_tab)
