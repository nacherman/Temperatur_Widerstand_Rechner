import tkinter as tk
from tkinter import ttk, messagebox
import decimal
import math

# Setze die Präzision auf 30 Dezimalstellen
decimal.getcontext().prec = 30

class TemperaturRechner:
    def __init__(self, root):
        self.root = root
        self.root.title("Temperaturabhängigkeit eines Widerstandes")
        self.root.geometry("600x400")

        # Titel
        self.label_title = tk.Label(root, text="Temperaturabhängigkeit eines Widerstandes", font=("Arial", 16, "bold"))
        self.label_title.pack(pady=10)

        # Frame für Auswahl der zu berechnenden Größe
        self.selection_frame = tk.Frame(root)
        self.selection_frame.pack(pady=10)

        self.label_select = tk.Label(self.selection_frame, text="Wähle die zu berechnende Größe:", font=("Arial", 12))
        self.label_select.pack()

        self.selected_var = tk.StringVar()
        self.radio_buttons = []
        variables = ["α", "Temperatur 1", "Temperatur 2", "Δϑ", "R_1", "R_2", "ΔR"]
        for var in variables:
            rb = tk.Radiobutton(self.selection_frame, text="", variable=self.selected_var, value=var, font=("Arial", 10), command=self.update_inputs)
            rb.pack(side="left", padx=5)
            self.radio_buttons.append(rb)

        # Frame für Eingabefelder
        self.input_frame = tk.Frame(root)
        self.input_frame.pack(pady=10)

        self.entries = {}
        self.exponents = {}
        self.labels = {
            "α": "Temperaturkoeffizient 1. Ordnung α",
            "Temperatur 1": "Temperatur 1",
            "Temperatur 2": "Temperatur 2",
            "Δϑ": "Temperaturdifferenz Δϑ",
            "R_1": "Widerstand bei Temperatur 1 R_1",
            "R_2": "Widerstand bei Temperatur 2 R_2",
            "ΔR": "Widerstandsänderung ΔR"
        }

        # Frame für Signifikante Stellen
        self.precision_frame = tk.Frame(root)
        self.precision_frame.pack(pady=5)
        tk.Label(self.precision_frame, text="Signifikante Stellen für Anzeige:", font=("Arial", 10)).pack(side="left")
        self.precision_entry = tk.Entry(self.precision_frame, font=("Arial", 10), width=5)
        self.precision_entry.insert(0, "4")
        self.precision_entry.pack(side="left", padx=5)

        # Frame für Beispiel-Button
        self.example_frame = tk.Frame(root)
        self.example_frame.pack(pady=5)
        self.example_button = tk.Button(self.example_frame, text="Beispiel", command=self.show_example)
        self.example_button.pack()

        # Frame für Ergebnis und Buttons
        self.result_frame = tk.Frame(root)
        self.result_frame.pack(pady=10, fill="both", expand=True)

        self.result_label = tk.Label(self.result_frame, text="", font=("Arial", 12))
        self.result_label.pack(pady=5)

        self.button_frame = tk.Frame(self.result_frame)
        self.button_frame.pack(pady=5)

        self.calculate_button = tk.Button(self.button_frame, text="Berechnen", command=self.calculate)
        self.calculate_button.pack(side="left", padx=5)

        self.explain_button = tk.Button(self.button_frame, text="Erklären", command=self.explain, state="disabled")
        self.explain_button.pack(side="left", padx=5)

        self.last_result = None
        self.last_inputs = {}
        self.converted_inputs = {}

        self.update_selection_labels()
        self.update_inputs()  # Initialisiere die Eingabefelder

    def update_selection_labels(self):
        variables = ["α", "Temperatur 1", "Temperatur 2", "Δϑ", "R_1", "R_2", "ΔR"]
        for rb, var in zip(self.radio_buttons, variables):
            rb.config(text=self.labels[var])

    def update_inputs(self):
        # Lösche vorhandene Widgets
        for widget in self.input_frame.winfo_children():
            widget.destroy()

        self.entries = {}
        self.exponents = {}
        variables = ["α", "Temperatur 1", "Temperatur 2", "Δϑ", "R_1", "R_2", "ΔR"]
        selected = self.selected_var.get()

        for var in variables:
            frame = tk.Frame(self.input_frame)
            frame.pack(fill="x", pady=2)

            label = tk.Label(frame, text=self.labels[var], font=("Arial", 10), anchor="w")
            label.pack(side="left", fill="x", expand=True)

            if var == "α":
                # Eingabe für den Koeffizienten
                coeff_entry = tk.Entry(frame, font=("Arial", 10), width=10)
                coeff_entry.pack(side="left", padx=5)
                self.entries[var] = coeff_entry

                tk.Label(frame, text="× 10^", font=("Arial", 10)).pack(side="left")

                # Dropdown für den Exponenten
                exponent_dropdown = ttk.Combobox(frame, values=[str(i) for i in range(-10, 0)], state="readonly", width=5)
                exponent_dropdown.set("-3")  # Standardwert
                exponent_dropdown.pack(side="left", padx=5)
                self.exponents[var] = exponent_dropdown

                tk.Label(frame, text="K⁻¹", font=("Arial", 10)).pack(side="left", padx=5)

                # Sperre beide Felder, wenn α ausgewählt ist
                if var == selected:
                    coeff_entry.config(state="disabled")
                    exponent_dropdown.config(state="disabled")
            else:
                entry = tk.Entry(frame, font=("Arial", 10), width=15)
                entry.pack(side="left", padx=5)
                self.entries[var] = entry

                if var in ["Temperatur 1", "Temperatur 2", "Δϑ"]:
                    unit_label = tk.Label(frame, text="°C", font=("Arial", 10))
                    unit_label.pack(side="left", padx=5)
                elif var in ["R_1", "R_2", "ΔR"]:
                    unit_label = tk.Label(frame, text="Ω", font=("Arial", 10))
                    unit_label.pack(side="left", padx=5)

                # Sperre das Feld, wenn die Variable ausgewählt ist
                if var == selected:
                    entry.config(state="disabled")

    def get_unit(self, var):
        units = {
            "α": "K^-1",
            "Temperatur 1": "°C",
            "Temperatur 2": "°C",
            "Δϑ": "°C",
            "R_1": "Ω",
            "R_2": "Ω",
            "ΔR": "Ω"
        }
        return units.get(var, "")

    def calculate(self):
        selected = self.selected_var.get()
        if not selected:
            messagebox.showerror("Fehler", "Bitte wähle eine zu berechnende Größe aus.")
            return

        try:
            # Eingaben aus den Feldern holen
            inputs = {}
            for var, entry in self.entries.items():
                value = entry.get().strip()
                if value:
                    inputs[var] = decimal.Decimal(value)

            # Exponent für α anwenden
            if "α" in inputs and "α" in self.exponents:
                exponent = int(self.exponents["α"].get())
                inputs["α"] = inputs["α"] * decimal.Decimal("10") ** exponent

            # Automatische Berechnungen für Temperaturen
            if "Temperatur 1" in inputs and "Temperatur 2" in inputs and "Δϑ" not in inputs:
                inputs["Δϑ"] = inputs["Temperatur 2"] - inputs["Temperatur 1"]
                self.entries["Δϑ"].config(state="normal")
                self.entries["Δϑ"].delete(0, tk.END)
                self.entries["Δϑ"].insert(0, f"{inputs['Δϑ']}")
                if "Δϑ" == selected:
                    self.entries["Δϑ"].config(state="disabled")
            elif "Temperatur 1" in inputs and "Δϑ" in inputs and "Temperatur 2" not in inputs:
                inputs["Temperatur 2"] = inputs["Temperatur 1"] + inputs["Δϑ"]
                self.entries["Temperatur 2"].config(state="normal")
                self.entries["Temperatur 2"].delete(0, tk.END)
                self.entries["Temperatur 2"].insert(0, f"{inputs['Temperatur 2']}")
                if "Temperatur 2" == selected:
                    self.entries["Temperatur 2"].config(state="disabled")
            elif "Temperatur 2" in inputs and "Δϑ" in inputs and "Temperatur 1" not in inputs:
                inputs["Temperatur 1"] = inputs["Temperatur 2"] - inputs["Δϑ"]
                self.entries["Temperatur 1"].config(state="normal")
                self.entries["Temperatur 1"].delete(0, tk.END)
                self.entries["Temperatur 1"].insert(0, f"{inputs['Temperatur 1']}")
                if "Temperatur 1" == selected:
                    self.entries["Temperatur 1"].config(state="disabled")

            # Automatische Berechnungen für Widerstände
            if "R_1" in inputs and "R_2" in inputs and "ΔR" not in inputs:
                inputs["ΔR"] = inputs["R_2"] - inputs["R_1"]
                self.entries["ΔR"].config(state="normal")
                self.entries["ΔR"].delete(0, tk.END)
                self.entries["ΔR"].insert(0, f"{inputs['ΔR']}")
                if "ΔR" == selected:
                    self.entries["ΔR"].config(state="disabled")
            elif "R_1" in inputs and "ΔR" in inputs and "R_2" not in inputs:
                inputs["R_2"] = inputs["R_1"] + inputs["ΔR"]
                self.entries["R_2"].config(state="normal")
                self.entries["R_2"].delete(0, tk.END)
                self.entries["R_2"].insert(0, f"{inputs['R_2']}")
                if "R_2" == selected:
                    self.entries["R_2"].config(state="disabled")
            elif "R_2" in inputs and "ΔR" in inputs and "R_1" not in inputs:
                inputs["R_1"] = inputs["R_2"] - inputs["ΔR"]
                self.entries["R_1"].config(state="normal")
                self.entries["R_1"].delete(0, tk.END)
                self.entries["R_1"].insert(0, f"{inputs['R_1']}")
                if "R_1" == selected:
                    self.entries["R_1"].config(state="disabled")

            # Definition der erforderlichen Variablen
            required_for = {
                "R_1": {"R_2", "α", "Δϑ"},
                "R_2": {"R_1", "α", "Δϑ"},
                "α": {"ΔR", "R_1", "Δϑ"},
                "Δϑ": {"ΔR", "α", "R_1"},  # Für Widerstandsformel
                "ΔR": {"α", "R_1", "Δϑ"},
                "Temperatur 1": {"Temperatur 2", "Δϑ"},
                "Temperatur 2": {"Temperatur 1", "Δϑ"}
            }
            required_vars = required_for.get(selected, set())
            missing_vars = required_vars - set(inputs.keys())
            if missing_vars:
                raise ValueError(f"Bitte gib Werte für {', '.join(missing_vars)} ein.")

            # Werte speichern für Erklärung
            self.last_inputs = inputs.copy()
            self.converted_inputs = inputs.copy()

            # Berechnung
            if selected == "R_1":
                R_2 = inputs["R_2"]
                alpha = inputs["α"]
                Delta_ϑ = inputs["Δϑ"]
                result = R_2 / (1 + alpha * Delta_ϑ)
            elif selected == "R_2":
                R_1 = inputs["R_1"]
                alpha = inputs["α"]
                Delta_ϑ = inputs["Δϑ"]
                result = R_1 * (1 + alpha * Delta_ϑ)
            elif selected == "ΔR":
                alpha = inputs["α"]
                R_1 = inputs["R_1"]
                Delta_ϑ = inputs["Δϑ"]
                result = alpha * R_1 * Delta_ϑ
            elif selected == "α":
                Delta_R = inputs["ΔR"]
                R_1 = inputs["R_1"]
                Delta_ϑ = inputs["Δϑ"]
                result = Delta_R / (R_1 * Delta_ϑ)
            elif selected == "Δϑ":
                Delta_R = inputs["ΔR"]
                R_1 = inputs["R_1"]
                alpha = inputs["α"]
                result = Delta_R / (alpha * R_1)
            elif selected == "Temperatur 1":
                Temp_2 = inputs["Temperatur 2"]
                Delta_ϑ = inputs["Δϑ"]
                result = Temp_2 - Delta_ϑ
            elif selected == "Temperatur 2":
                Temp_1 = inputs["Temperatur 1"]
                Delta_ϑ = inputs["Δϑ"]
                result = Temp_1 + Delta_ϑ

            # Runden für die Anzeige
            precision = int(self.precision_entry.get())
            rounded_result = round(float(result), precision)
            self.result_label.config(text=f"{selected} = {rounded_result} {self.get_unit(selected)}")
            self.last_result = result
            self.explain_button.config(state="normal")

            # Ergebnisse in die Felder schreiben
            if selected == "α":
                # Berechne Koeffizient und Exponent für α
                if result == 0:
                    coefficient = 0
                    e = -3
                else:
                    e = math.floor(math.log10(float(abs(result))))
                    if e > -1:
                        e = -1
                    elif e < -10:
                        e = -10
                    coefficient = result / decimal.Decimal(10 ** e)

                # Felder temporär aktivieren
                self.entries["α"].config(state="normal")
                self.exponents["α"].config(state="normal")

                # Werte setzen
                self.entries["α"].delete(0, tk.END)
                self.entries["α"].insert(0, f"{coefficient:.4f}")
                self.exponents["α"].set(str(e))

                # Felder wieder sperren
                self.entries["α"].config(state="disabled")
                self.exponents["α"].config(state="disabled")
            else:
                # Für andere Variablen
                self.entries[selected].config(state="normal")
                self.entries[selected].delete(0, tk.END)
                self.entries[selected].insert(0, f"{rounded_result}")
                self.entries[selected].config(state="disabled")

        except ValueError as e:
            messagebox.showerror("Fehler", str(e))
        except decimal.InvalidOperation:
            messagebox.showerror("Fehler", "Ungültige Eingabe. Bitte gib numerische Werte ein.")
        except decimal.DivisionByZero:
            messagebox.showerror("Fehler", "Division durch Null ist nicht erlaubt.")

    def explain(self):
        if self.last_result is None:
            return

        selected = self.selected_var.get()
        inputs = self.last_inputs
        explain_window = tk.Toplevel(self.root)
        explain_window.title("Erklärung des Lösungswegs")
        explain_window.geometry("600x400")

        text = tk.Text(explain_window, font=("Arial", 10))
        text.pack(pady=10, padx=10, fill="both", expand=True)

        # Grundformel
        text.insert(tk.END, "Grundformel:\n")
        if selected in ["R_1", "R_2", "α", "Δϑ"]:
            text.insert(tk.END, "R_2 = R_1 * (1 + α * Δϑ)\n\n")
        elif selected == "ΔR":
            text.insert(tk.END, "ΔR = α * R_1 * Δϑ\n\n")
        elif selected in ["Temperatur 1", "Temperatur 2"]:
            text.insert(tk.END, "Temperatur 2 = Temperatur 1 + Δϑ\n\n")

        # Umgeformte Formel
        text.insert(tk.END, "Umgeformte Formel:\n")
        if selected == "R_1":
            text.insert(tk.END, "R_1 = R_2 / (1 + α * Δϑ)\n")
        elif selected == "R_2":
            text.insert(tk.END, "R_2 = R_1 * (1 + α * Δϑ)\n")
        elif selected == "ΔR":
            text.insert(tk.END, "ΔR = α * R_1 * Δϑ\n")
        elif selected == "α":
            text.insert(tk.END, "α = ΔR / (R_1 * Δϑ)\n")
        elif selected == "Δϑ":
            text.insert(tk.END, "Δϑ = ΔR / (α * R_1)\n")
        elif selected == "Temperatur 1":
            text.insert(tk.END, "Temperatur 1 = Temperatur 2 - Δϑ\n")
        elif selected == "Temperatur 2":
            text.insert(tk.END, "Temperatur 2 = Temperatur 1 + Δϑ\n")
        text.insert(tk.END, "\n")

        # Formel mit Zahlenwerten
        text.insert(tk.END, "Formel mit Zahlenwerten:\n")
        if selected == "R_1":
            R_2 = inputs["R_2"]
            alpha = inputs["α"]
            Delta_ϑ = inputs["Δϑ"]
            text.insert(tk.END, f"R_1 = {R_2} / (1 + {alpha} * {Delta_ϑ})\n")
            text.insert(tk.END, f"R_1 = {R_2} / {1 + alpha * Delta_ϑ}\n")
        elif selected == "R_2":
            R_1 = inputs["R_1"]
            alpha = inputs["α"]
            Delta_ϑ = inputs["Δϑ"]
            text.insert(tk.END, f"R_2 = {R_1} * (1 + {alpha} * {Delta_ϑ})\n")
            text.insert(tk.END, f"R_2 = {R_1} * {1 + alpha * Delta_ϑ}\n")
        elif selected == "ΔR":
            alpha = inputs["α"]
            R_1 = inputs["R_1"]
            Delta_ϑ = inputs["Δϑ"]
            text.insert(tk.END, f"ΔR = {alpha} * {R_1} * {Delta_ϑ}\n")
        elif selected == "α":
            Delta_R = inputs["ΔR"]
            R_1 = inputs["R_1"]
            Delta_ϑ = inputs["Δϑ"]
            text.insert(tk.END, f"α = {Delta_R} / ({R_1} * {Delta_ϑ})\n")
            text.insert(tk.END, f"α = {Delta_R} / {R_1 * Delta_ϑ}\n")
        elif selected == "Δϑ":
            Delta_R = inputs["ΔR"]
            R_1 = inputs["R_1"]
            alpha = inputs["α"]
            text.insert(tk.END, f"Δϑ = {Delta_R} / ({alpha} * {R_1})\n")
            text.insert(tk.END, f"Δϑ = {Delta_R} / {alpha * R_1}\n")
        elif selected == "Temperatur 1":
            Temp_2 = inputs["Temperatur 2"]
            Delta_ϑ = inputs["Δϑ"]
            text.insert(tk.END, f"Temperatur 1 = {Temp_2} - {Delta_ϑ}\n")
        elif selected == "Temperatur 2":
            Temp_1 = inputs["Temperatur 1"]
            Delta_ϑ = inputs["Δϑ"]
            text.insert(tk.END, f"Temperatur 2 = {Temp_1} + {Delta_ϑ}\n")
        text.insert(tk.END, "\n")

        # Ergebnis
        text.insert(tk.END, "Ergebnis:\n")
        precision = int(self.precision_entry.get())
        rounded_result = round(float(self.last_result), precision)
        text.insert(tk.END, f"{selected} = {rounded_result} {self.get_unit(selected)}\n")

    def show_example(self):
        selected = self.selected_var.get()
        if not selected:
            messagebox.showerror("Fehler", "Bitte wähle eine zu berechnende Größe aus.")
            return

        example_window = tk.Toplevel(self.root)
        example_window.title("Beispiel")
        example_window.geometry("600x400")

        text = tk.Text(example_window, font=("Arial", 10))
        text.pack(pady=10, padx=10, fill="both", expand=True)

        # Beispielwerte
        example_inputs = {
            "α": decimal.Decimal("42") * decimal.Decimal("10") ** -3,
            "Temperatur 1": decimal.Decimal("20"),
            "Temperatur 2": decimal.Decimal("25.6142857142857142857142857143"),
            "Δϑ": decimal.Decimal("5.61428571428571428571428571429"),
            "R_1": decimal.Decimal("10"),
            "R_2": decimal.Decimal("12.358"),
            "ΔR": decimal.Decimal("2.358")
        }

        text.insert(tk.END, f"Beispiel für die Berechnung von {selected}:\n\n")
        text.insert(tk.END, "Gegebene Werte:\n")
        for var, value in example_inputs.items():
            if var != selected:
                unit = self.get_unit(var)
                text.insert(tk.END, f"{var} = {value} {unit}\n")

        text.insert(tk.END, "\nGrundformel:\n")
        if selected in ["R_1", "R_2", "α", "Δϑ"]:
            text.insert(tk.END, "R_2 = R_1 * (1 + α * Δϑ)\n\n")
        elif selected == "ΔR":
            text.insert(tk.END, "ΔR = α * R_1 * Δϑ\n\n")
        elif selected in ["Temperatur 1", "Temperatur 2"]:
            text.insert(tk.END, "Temperatur 2 = Temperatur 1 + Δϑ\n\n")

        text.insert(tk.END, "Umgeformte Formel:\n")
        if selected == "R_1":
            text.insert(tk.END, "R_1 = R_2 / (1 + α * Δϑ)\n")
            R_2 = example_inputs["R_2"]
            alpha = example_inputs["α"]
            Delta_ϑ = example_inputs["Δϑ"]
            text.insert(tk.END, f"R_1 = {R_2} / (1 + {alpha} * {Delta_ϑ})\n")
            text.insert(tk.END, f"R_1 = {R_2} / {1 + alpha * Delta_ϑ}\n")
        elif selected == "R_2":
            text.insert(tk.END, "R_2 = R_1 * (1 + α * Δϑ)\n")
            R_1 = example_inputs["R_1"]
            alpha = example_inputs["α"]
            Delta_ϑ = example_inputs["Δϑ"]
            text.insert(tk.END, f"R_2 = {R_1} * (1 + {alpha} * {Delta_ϑ})\n")
            text.insert(tk.END, f"R_2 = {R_1} * {1 + alpha * Delta_ϑ}\n")
        elif selected == "ΔR":
            text.insert(tk.END, "ΔR = α * R_1 * Δϑ\n")
            alpha = example_inputs["α"]
            R_1 = example_inputs["R_1"]
            Delta_ϑ = example_inputs["Δϑ"]
            text.insert(tk.END, f"ΔR = {alpha} * {R_1} * {Delta_ϑ}\n")
        elif selected == "α":
            text.insert(tk.END, "α = ΔR / (R_1 * Δϑ)\n")
            Delta_R = example_inputs["ΔR"]
            R_1 = example_inputs["R_1"]
            Delta_ϑ = example_inputs["Δϑ"]
            text.insert(tk.END, f"α = {Delta_R} / ({R_1} * {Delta_ϑ})\n")
            text.insert(tk.END, f"α = {Delta_R} / {R_1 * Delta_ϑ}\n")
        elif selected == "Δϑ":
            text.insert(tk.END, "Δϑ = ΔR / (α * R_1)\n")
            Delta_R = example_inputs["ΔR"]
            R_1 = example_inputs["R_1"]
            alpha = example_inputs["α"]
            text.insert(tk.END, f"Δϑ = {Delta_R} / ({alpha} * {R_1})\n")
            text.insert(tk.END, f"Δϑ = {Delta_R} / {alpha * R_1}\n")
        elif selected == "Temperatur 1":
            text.insert(tk.END, "Temperatur 1 = Temperatur 2 - Δϑ\n")
            Temp_2 = example_inputs["Temperatur 2"]
            Delta_ϑ = example_inputs["Δϑ"]
            text.insert(tk.END, f"Temperatur 1 = {Temp_2} - {Delta_ϑ}\n")
        elif selected == "Temperatur 2":
            text.insert(tk.END, "Temperatur 2 = Temperatur 1 + Δϑ\n")
            Temp_1 = example_inputs["Temperatur 1"]
            Delta_ϑ = example_inputs["Δϑ"]
            text.insert(tk.END, f"Temperatur 2 = {Temp_1} + {Delta_ϑ}\n")
        text.insert(tk.END, "\n")

        # Ergebnis
        text.insert(tk.END, "Ergebnis:\n")
        if selected == "R_1":
            result = example_inputs["R_2"] / (1 + example_inputs["α"] * example_inputs["Δϑ"])
        elif selected == "R_2":
            result = example_inputs["R_1"] * (1 + example_inputs["α"] * example_inputs["Δϑ"])
        elif selected == "ΔR":
            result = example_inputs["α"] * example_inputs["R_1"] * example_inputs["Δϑ"]
        elif selected == "α":
            result = example_inputs["ΔR"] / (example_inputs["R_1"] * example_inputs["Δϑ"])
        elif selected == "Δϑ":
            result = example_inputs["ΔR"] / (example_inputs["α"] * example_inputs["R_1"])
        elif selected == "Temperatur 1":
            result = example_inputs["Temperatur 2"] - example_inputs["Δϑ"]
        elif selected == "Temperatur 2":
            result = example_inputs["Temperatur 1"] + example_inputs["Δϑ"]
        precision = 4
        rounded_result = round(float(result), precision)
        text.insert(tk.END, f"{selected} = {rounded_result} {self.get_unit(selected)}\n")

def main():
    root = tk.Tk()
    app = TemperaturRechner(root)
    root.mainloop()

if __name__ == "__main__":
    main()