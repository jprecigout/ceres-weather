# 🌡️☀️ Céres Weather : Solar Temperature & Humidity Tracker

<p align="center">
    <img src="logo.png" alt="Logo" width="200">
</p>

Céres Weather, Tracker autonome de **température et d'humidité** basé sur un **Raspberry Pi Pico W**, programmé en **MicroPython** et alimenté par énergie solaire.

L'objectif du projet est de réaliser un système de mesure basse consommation capable de fonctionner de manière autonome grâce à une batterie rechargée par un panneau solaire.

---

## 📋 Fonctionnalités

* 🌡️ Mesure de la température
* 💧 Mesure de l'humidité
* ☀️ Alimentation par panneau solaire
* 🔋 Batterie rechargeable
* ⚡ Fonctionnement basse consommation
* 🐍 Firmware développé en MicroPython

---

## 🧰 Matériel

### Contrôleur

* **Raspberry Pi Pico W**
* MicroPython

### Capteur

Le projet peut utiliser différents capteurs de température/humidité compatibles avec le Raspberry Pi Pico, par exemple :

* DHT11
* DHT22 / AM2302
* BME280
* SHT30

Le choix du capteur dépend de la précision et de la consommation recherchées.

### Alimentation solaire

Configuration prévue :

```text
☀️ Panneau solaire
       │
       ▼
   🔋 Chargeur
       │
       ▼
   🔋 Batterie Li-Ion
       │
       ▼
 Raspberry Pi Pico W
       │
       ▼
 Capteur température / humidité
```

Exemple de configuration :

* Panneau solaire : **5 V / 2,5 W**
* Batterie Li-Ion / Li-Po : **3,7 V / 2000 mAh**
* Module de charge : **TP4056**
* Raspberry Pi Pico / Pico W

> ⚠️ Le circuit de charge doit être adapté à la batterie utilisée. Le TP4056 est un chargeur Li-Ion/Li-Po à cellule unique et nécessite une alimentation correctement régulée.

---

## 🔌 Architecture

```text
                   ☀️
              PANNEAU SOLAIRE
                    │
                    ▼
              ┌───────────┐
              │  CHARGEUR │
              │  TP4056   │
              └─────┬─────┘
                    │
                    ▼
              ┌───────────┐
              │ BATTERIE  │
              │  3.7 V    │
              └─────┬─────┘
                    │
                    ▼
          ┌───────────────────┐
          │  Raspberry Pi Pico│
          │    MicroPython    │
          └─────────┬─────────┘
                    │
             I²C / GPIO
                    │
                    ▼
          ┌───────────────────┐
          │ Capteur T° / Hum. │
          └───────────────────┘
```

---

## 📁 Structure du projet

```text
ceres_weather/
│
├── main.py
│
├── ceres_config.py
├── ceres_network.py
├── secrets.json
└── README.md
```

### `main.py`

Point d'entrée principal du programme MicroPython.

Il initialise les différents composants et lance la boucle de mesure.


### `ceres_config.py`

Centralise les paramètres du projet en se basant sur le fichier secrets.json.


### `ceres_network.py`

Gestion de la connectivité au réseau wifi et au broker MQTT

### `secrets.json`

Stoque toutes les informations (configuration, mot de passe ...)

---

## 🐍 MicroPython

Le firmware est développé avec **MicroPython**.

Le Raspberry Pi Pico exécute directement le programme Python présent sur sa mémoire flash.

Le fichier principal est :

```text
main.py
```

Au démarrage, MicroPython exécute automatiquement :

```text
boot.py
   ↓
main.py
```

---

### Installation de MicroPython

Flasher une version récente de MicroPython adaptée au Raspberry Pi Pico.

Après installation, connecter le Pico en USB.

### `Vscode`

Installé MicroPico Visual Studio Code Extension (aka Pico-W-Go)

### `mpremote`

`mpremote` peut être utilisé pour communiquer avec la carte :

```bash
pip install mpremote
```

Vérifier l'installation :

```bash
mpremote --version
```

Lister les ports disponibles sous Linux :

```bash
ls /dev/ttyACM*
```

Par exemple :

```text
/dev/ttyACM0
```

---

## 🚀 Exécuter le programme

Pour envoyer et exécuter le fichier courant :

```bash
mpremote connect /dev/ttyACM0 run main.py
```

Pour copier `main.py` sur le Pico :

```bash
mpremote connect /dev/ttyACM0 fs cp main.py :main.py
```

Puis redémarrer la carte :

```bash
mpremote connect /dev/ttyACM0 reset
```

---

## 📊 Acquisition des données

Le fonctionnement général est :

```text
Démarrage
    │
    ▼
Initialisation du Pico
    │
    ▼
Initialisation du capteur
    │
    ▼
Lecture température
    │
    ▼
Lecture humidité
    │
    ▼
Enregistrement / transmission
    │
    ▼
Attente
    │
    ▼
Nouvelle mesure
```
---

## 🔋 Gestion de l'énergie

L'autonomie est un élément essentiel du projet.

Entre deux mesures, le Raspberry Pi Pico peut être placé dans un mode basse consommation afin de réduire la consommation électrique.

Le principe est :

```text
Mesure
  │
  ▼
Traitement
  │
  ▼
Transmission
  │
  ▼
Deep Sleep / Low Power
  │
  │
  └──────────────► Réveil
                     │
                     ▼
                   Mesure
```

Pour un système solaire autonome, la stratégie de consommation doit être adaptée à la puissance disponible du panneau solaire et à la capacité de la batterie.

---

## 🌐 Réseau

```text
                    ☀️
                    │
              Solar Tracker
                    │
             Raspberry Pi Pico W
                    │
                  Wi-Fi
                    │
                    ▼
             ┌──────────────┐
             │     MQTT     │
             └──────┬───────┘
                    │
                    ▼
                  Pollen
                    │
                    ▼
               📊 Dashboard
```

Les données sont publiées sous forme de messages MQTT :

```text
pollen/sensors
```

## 🔐 Sécurité

Les informations sensibles ne sont pas stockées directement dans Git.

Il faut dupliquer le fichier secrets-example.json en secrets.json et le remplir. 

---

## 👤 Auteur

**Jérôme Précigout**

Projet : **Solar Temperature & Humidity Tracker**

Développé avec ❤️, ☀️ et MicroPython.