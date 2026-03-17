import numpy as np
class Paziente:
    def __init__(self, nome, cognome, codice_fiscale, eta, peso, analisi_effettuate=None):
        self.nome = nome
        self.cognome = cognome
        self.codice_fiscale = codice_fiscale
        self.eta = eta
        self.peso = peso
        self.analisi_effettuate = analisi_effettuate if analisi_effettuate is not None else []
        self.risultati_analisi = np.array([
            analisi.risultato for analisi in self.analisi_effettuate
        ])
    def scheda_personale(self):
        return (
            f"Paziente: {self.nome} {self.cognome}, "
            f"CF: {self.codice_fiscale}, "
            f"Età: {self.eta}, "
            f"Peso: {self.peso} kg"
        )
    def statistiche_analisi(self):
        if len(self.risultati_analisi) == 0:
            return "Nessuna analisi disponibile"

        return (
            f"media = {np.mean(self.risultati_analisi)}\n"
            f"massimo = {np.max(self.risultati_analisi)}\n"
            f"minimo = {np.min(self.risultati_analisi)}\n"
            f"deviazione_standard = {np.std(self.risultati_analisi)}"
        )

class Medico:
    def __init__(self,nome,cognome,specializzazione):
        self.nome = nome 
        self.cognome = cognome 
        self.specializzazione = specializzazione
    def visita_paziente(self, paziente):
        print(f"Il medico {self.nome} {self.cognome} sta visitando {paziente.nome} {paziente.cognome}")
    
class Analisi:
    def __init__(self,tipo,risultato):
        self.tipo = tipo
        self.risultato = risultato
    def valuta(self):
        if self.tipo.lower() == "emocromo":
            if self.risultato == 23:
                return("Tutto a posto!")
            return("Recati in farmacia e fatti dare xyz")
        elif self.tipo.lower() == "glicemia":
            if self.risultato == 35:
                return("Tutto a posto!")
            return("Recati in farmacia e fatti dare xyz")
        elif self.tipo.lower() == "colesterolo":
            if self.risultato == 47:
                return("Tutto a posto!")
            return("Recati in farmacia e fatti dare xyz")
        else:
            return("Cambia medico")

# Dati di esempio
analisi1 = Analisi("emocromo", 28)
analisi2 = Analisi("glicemia", 92)
analisi3 = Analisi("colesterolo", 210)

paziente1 = Paziente(
    "Edoardo",
    "Martinis",
    "MRTDRD01A01H501Z",
    22,
    70,
    [analisi1, analisi2, analisi3]
)

medico1 = Medico("Luca", "Bianchi", "Medicina Generale")

print(paziente1.scheda_personale())
medico1.visita_paziente(paziente1)

for analisi in paziente1.analisi_effettuate:
    print(f"{analisi.tipo}: {analisi.risultato} -> {analisi.valuta()}")

print("\nStatistiche analisi:")
print(paziente1.statistiche_analisi())

def main():
    medico1 = Medico("Ettore","Martinis","cardiologo")
    medico2 = Medico("Emanuele","Dursi","urologo")
    medico3 = Medico("Maria","Maccarone","dermatologo")
    analisi_1 = Analisi("emocromo",34)
    analisi_2 = Analisi("glicemia",95)
    analisi_3 = Analisi("colesterolo",107)
    analisi_4 = Analisi("emocromo",26)
    analisi_5 = Analisi("glicemia",82)
    analisi_6 = Analisi("colesterolo",120)
    analisi_7 = Analisi("emocromo",45)
    analisi_8 = Analisi("glicemia",78)
    analisi_9 = Analisi("colesterolo",100)
    analisi_10 = Analisi("emocromo",33)
    analisi_11 = Analisi("glicemia",80)
    analisi_12 = Analisi("colesterolo",95)
    analisi_13 = Analisi("emocromo",40)
    analisi_14 = Analisi("glicemia",90)
    analisi_15 = Analisi("colesterolo",105)
    paziente1 = Paziente(
        "Edoardo",
        "Martinis",
        "MRTDRD01A01H501Z",
        22,
        70,
        [analisi_1, analisi_2, analisi_3]
    )
    paziente2 = Paziente(
        "Marco",
        "Carta",
        "CRTMRC07A01H501Z",
        21,
        75,
        [analisi_4, analisi_5, analisi_6]
    )
    paziente3 = Paziente(
        "Anna",
        "Banti",
        "BNTNNA05A01H501Z",
        22,
        81,
        [analisi_7, analisi_8, analisi_9]
    )
    paziente4 = Paziente(
        "Emma",
        "Giani",
        "GNIMMA05A01H501Z",
        20,
        65,
        [analisi_10, analisi_11, analisi_12]
    )
    paziente5 = Paziente(
        "Giulia",
        "Vezza",
        "VZZGLA05A01H501Z",
        24,
        71,
        [analisi_13, analisi_14, analisi_15]
    )
    print(paziente1.scheda_personale())
    print(paziente1.statistiche_analisi())
    medico1.visita_paziente(paziente1)
    print(paziente2.scheda_personale())
    print(paziente2.statistiche_analisi())
    medico2.visita_paziente(paziente2)
    print(paziente3.scheda_personale())
    print(paziente3.statistiche_analisi())
    medico3.visita_paziente(paziente3)
    print(paziente4.scheda_personale())
    print(paziente4.statistiche_analisi())
    medico3.visita_paziente(paziente4)
    print(paziente5.scheda_personale())
    print(paziente5.statistiche_analisi())
    medico3.visita_paziente(paziente5)


if __name__ == "__main__":
    main()