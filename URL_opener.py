import webbrowser

#math
url_math = "#zoom-link-here#"

#pltl
url_pltl = "#zoom-link-here#"

print("What class do you need to join?")
url_select = input("Type 1 for math\nType 2 for pltl: ")

if url_select == "1":
    webbrowser.open(url_math)
elif url_select == "2":
    webbrowser.open(url_pltl)
else:
    print("Invalid Class type")