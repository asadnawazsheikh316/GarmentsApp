# -*- coding: utf-8 -*-
"""
Created on Mon Oct  6 20:58:08 2025

@author: Hp
"""

import os
from flask import Flask, render_template, request, session, jsonify

from models import db, Style_Desc


app = Flask(__name__,
            static_url_path='', 
            static_folder='static',
            template_folder='templates')

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)



@app.route('/')
def home():
    
    return render_template("index.html")


@app.route('/GoodsInForm', methods=['POST'])
def GoodsInForm():
    if request.method == 'POST':
        if request.form['Style'] and request.form['Description']:
            Supplier = request.form['Supplier']
            Factory = request.form['Factory']
            Style = request.form['Style']
            Description = request.form['Description']
            Department = request.form['Department']
            Season = request.form['Season']
            Type = request.form['Type']
            Packaging = request.form['Packaging']
            
            db_session = db.session
            
            style_insert = Style_Desc(Supplier = Supplier,
                                Factory = Factory,
                                Style = Style,
                                Description = Description,
                                Department = Department,
                                Season = Season,
                                Type = Type,
                                Packaging = Packaging)
            
            db_session.add(style_insert)
            db_session.commit()
            
            
            db_session.remove()
            

        
    
    results = {'success': True}
    
    return jsonify(results)


@app.route('/GoodsInfo/<int:id>', methods=['GET'])
def GoodsInfo(id):
    if request.method == 'GET':
        
        Style_Details = []
        
        db_session = db.session
        
        Style = db_session.query(Style_Desc).filter(Style_Desc.id == id).all()

        db_session.remove()
        
        
        for row in Style:
            Style_Details.append({"Id": row.id, 
                                  "Supplier" : row.Supplier,
                                "Factory" : row.Factory,
                                "Style" : row.Style,
                                "Description" : row.Description,
                                "Department" : row.Department,
                                "Season" : row.Season,
                                "Type" : row.Type,
                                "Packaging" : row.Packaging})
                
        

        return jsonify(Style_Details)
        
    return home()




if __name__ == '__main__':
    app.secret_key = 'mlvdsmklf892583rjkweglfkdasnmdvsadasfdmfndkjrhi892095025235366fmddfa'
    app.run(debug=False)
