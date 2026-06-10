import tkinter as tk 
from tkinter import filedialog, messagebox 
from pathlib import Path 
import customtkinter as ctk

# Deine bestehenden Imports 
from components.csvFile_auslesen import csv_auslesen 
from components.csvFile_analysieren import brutto_calculation 
from components.csv_jsonFile_ausgeben import csvFile_ausgeben, jsonFile_ausgeben 

BASE_DIR = Path(__file__).resolve().parent.parent 
DEFAULT_INPUT = BASE_DIR / "resources" / "csv" / "input" / "produkte.csv" 
DEFAULT_OUTPUT_CSV = BASE_DIR / "resources" / "csv" / "output" / "produkte_ergebnis.csv" 
DEFAULT_OUTPUT_JSON = BASE_DIR / "resources" / "json" / "output" / "produkte_ergebnis.json" 

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class App: 
    def __init__(self, root): 
        self.root = root 
        self.root.title("Brutto-Rechner & Exporteur") 
        self.root.geometry("640x280") 
        self.root.resizable(False, False) 
         
        self.input_path_var = tk.StringVar(value=str(DEFAULT_INPUT)) 
        self.output_csv_var = tk.StringVar(value=str(DEFAULT_OUTPUT_CSV)) 
        self.output_json_var = tk.StringVar(value=str(DEFAULT_OUTPUT_JSON)) 
         
        self.create_widgets() 

    def create_widgets(self): 
        ctk.CTkLabel(self.root, text="Eingabedatei (CSV):", font=("Arial", 12, "bold")).grid(row=0, column=0, sticky="w", padx=15, pady=15) 
        ctk.CTkEntry(self.root, textvariable=self.input_path_var, width=340).grid(row=0, column=1, pady=15) 
        ctk.CTkButton(self.root, text="Durchsuchen", width=100, command=self.browse_input).grid(row=0, column=2, padx=10, pady=15) 

        ctk.CTkLabel(self.root, text="Ausgabe (CSV):", font=("Arial", 12, "bold")).grid(row=1, column=0, sticky="w", padx=15, pady=10) 
        ctk.CTkEntry(self.root, textvariable=self.output_csv_var, width=340).grid(row=1, column=1, pady=10) 
        ctk.CTkButton(self.root, text="Durchsuchen", width=100, command=self.browse_output_csv).grid(row=1, column=2, padx=10, pady=10) 

        ctk.CTkLabel(self.root, text="Ausgabe (JSON):", font=("Arial", 12, "bold")).grid(row=2, column=0, sticky="w", padx=15, pady=10) 
        ctk.CTkEntry(self.root, textvariable=self.output_json_var, width=340).grid(row=2, column=1, pady=10) 
        ctk.CTkButton(self.root, text="Durchsuchen", width=100, command=self.browse_output_json).grid(row=2, column=2, padx=10, pady=10) 

        self.start_btn = ctk.CTkButton(
            self.root, 
            text="Berechnung starten", 
            fg_color="#2ec4b6", 
            hover_color="#0f9f90", 
            text_color="white",
            font=("Arial", 13, "bold"), 
            height=40,
            command=self.process_data
        ) 
        self.start_btn.grid(row=3, column=0, columnspan=3, sticky="we", padx=15, pady=20) 

    def browse_input(self): 
        file = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")]) 
        if file: 
            self.input_path_var.set(file) 

    def browse_output_csv(self): 
        file = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")]) 
        if file: 
            self.output_csv_var.set(file) 

    def browse_output_json(self): 
        file = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON Files", "*.json")]) 
        if file: 
            self.output_json_var.set(file) 

    def process_data(self): 
        try: 
            input_path = Path(self.input_path_var.get()) 
            output_csv = Path(self.output_csv_var.get()) 
            output_json = Path(self.output_json_var.get()) 

            output_csv.parent.mkdir(parents=True, exist_ok=True) 
            output_json.parent.mkdir(parents=True, exist_ok=True) 

            raw_lines = csv_auslesen(input_path) 
            calculated_lines = brutto_calculation(raw_lines) 
             
            csvFile_ausgeben(calculated_lines, output_csv) 
            jsonFile_ausgeben(calculated_lines, output_json) 

            messagebox.showinfo("Erfolg", "Daten wurden erfolgreich berechnet und exportiert!") 
             
        except Exception as e: 
            messagebox.showerror("Fehler", f"Ein Fehler ist aufgetreten:\n{str(e)}") 


if __name__ == "__main__": 
    root = ctk.CTk() 
    app = App(root) 
    root.mainloop()