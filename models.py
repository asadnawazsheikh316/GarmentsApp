# -*- coding: utf-8 -*-
"""
Created on Tue Oct  7 22:38:39 2025

@author: Hp
"""

from flask_sqlalchemy import SQLAlchemy

from sqlalchemy.sql import func





db = SQLAlchemy()


class Style_Desc(db.Model):
    
    __tablename__ = "style_desc"
    id = db.Column(db.Integer, primary_key=True)
    Supplier = db.Column(db.String(100), nullable=False)
    Factory = db.Column(db.String(100), nullable=False)
    Style = db.Column(db.Integer, unique=True, nullable=False)
    Description = db.Column(db.String(100), nullable=False)
    Season = db.Column(db.String(5), nullable=False)
    Type = db.Column(db.String(5), nullable=False)
    Department = db.Column(db.Integer, nullable=False)
    Packaging = db.Column(db.String(5), nullable=False)
    Date_Time = db.Column(db.DateTime(timezone=True), server_default=func.now())

    def __repr__(self):
        return f'<Style_Desc {self.id}>'