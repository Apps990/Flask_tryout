from flask import Flask, render_template
app=Flask(__name__)
if __name__ == '__main__':   
    app.run(port=5000,debug=True)
    
@app.route('/')
def home():    
    return render_template("home.html")

@app.route('/prijzen')
def prijzen():    
    items = [        
     {             "product": "vanille-ijs 1 liter",            
                    "prijs": "2 euro"         },       
         {          "product": "chocolade-ijs 1 liter",                 
                    "prijs": "2 euro",      
                    "app": "Hello world! / basic Flask code"   }]
    return render_template("prijzen.html", items=items)

@app.route('/recepten')
def recepten():   
     items = [
         {             "recept": "Tiramisu di nona",             
                        "img": "tiramisu.png"         },         
               {        "recept": "IJstaart met chocolade",             
                        "img": "ijstaart.png"      
                        }]    
     return render_template("recepten.html", items=items)

# Met het commando git checkout kun je navigeren tussen de branches die door git branch zijn aangemaakt . 
# Door een branch uit te checken, worden de bestanden in de werkmap bijgewerkt zodat ze overeenkomen met 
# de versie die in die branch is opgeslagen. Bovendien geeft het Git 
# de opdracht om alle nieuwe commits op die branch te registreren.

