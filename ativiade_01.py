import  json
from    time import sleep
from    threading import Thread
from    tkinter import Tk, Label, DoubleVar, BooleanVar, StringVar
import  paho.mqtt.client as mqtt
root = Tk()


class AppWindow:
    def __init__(self, master, backend=None):
        self.master = master
        master.title("Estação Meteorológica - Monitoramento em Tempo Real")

        # bloquear redimensionamento da janela
        master.resizable(False, False)

        doublevar_temp      = DoubleVar()
        doublevar_umidade   = DoubleVar()
        doublevar_vel_vento = DoubleVar()
        doublevar_dir_vento = DoubleVar()

        stringvar_temp = StringVar()
        stringvar_umidade = StringVar()
        stringvar_vel_vento = StringVar()
        stringvar_dir_vento = StringVar()
        stringvar_alarme = StringVar()

        stringvar_temp.set("Temp [Celsius]")
        stringvar_umidade.set("Umidade [%]")
        stringvar_vel_vento.set("Vel. vento [m/s]")
        stringvar_dir_vento.set("Dir. vento [graus]")


        FONT_NAME = "Arial"
        FONT_SIZE = 14
        FONT_WEIGHT = "bold"
        PAD_X = 5
        PAD_Y = 5

        root.columnconfigure(0, weight=1)
        root.columnconfigure(1, weight=1)
        root.columnconfigure(2, weight=1)
        root.columnconfigure(3, weight=1)
        root.columnconfigure(4, weight=1)

        label_temp = Label(root, text=stringvar_temp.get(), font=(FONT_NAME, FONT_SIZE, FONT_WEIGHT))
        label_temp.grid(row=0, column=0, sticky="ew", padx=PAD_X, pady=PAD_Y)

        label_umidade = Label(root, text=stringvar_umidade.get(), font=(FONT_NAME, FONT_SIZE, FONT_WEIGHT))
        label_umidade.grid(row=0, column=1, sticky="ew", padx=PAD_X, pady=PAD_Y)

        label_vel_vento = Label(root, text=stringvar_vel_vento.get(), font=(FONT_NAME, FONT_SIZE, FONT_WEIGHT))
        label_vel_vento.grid(row=0, column=2, sticky="ew", padx=PAD_X, pady=PAD_Y)

        label_dir_vento = Label(root, text=stringvar_dir_vento.get(), font=(FONT_NAME, FONT_SIZE, FONT_WEIGHT))
        label_dir_vento.grid(row=0, column=3, sticky="ew", padx=PAD_X, pady=PAD_Y)

        label_alarme = Label(root, text="Alarme", font=(FONT_NAME, FONT_SIZE, FONT_WEIGHT))
        label_alarme.grid(row=0, column=4, sticky="ew", padx=PAD_X, pady=PAD_Y)

        # indicadores
        self.doublevar_temp = DoubleVar()
        label_temp_ind = Label(root, textvariable=self.doublevar_temp, font=(FONT_NAME, FONT_SIZE, FONT_WEIGHT),
            background="black", foreground="yellow")
        label_temp_ind.grid(row=1, column=0, sticky="ew", padx=PAD_X, pady=PAD_Y)

        self.doublevar_umidade = DoubleVar()
        label_umidade_ind = Label(root, textvariable=self.doublevar_umidade, font=(FONT_NAME, FONT_SIZE, FONT_WEIGHT),
            background="black", foreground="yellow")
        label_umidade_ind.grid(row=1, column=1, sticky="ew", padx=PAD_X, pady=PAD_Y)

        self.doublevar_vel_vento = DoubleVar()
        label_vel_vento_ind = Label(root, textvariable=self.doublevar_vel_vento, font=(FONT_NAME, FONT_SIZE, FONT_WEIGHT),
            background="black", foreground="yellow")
        label_vel_vento_ind.grid(row=1, column=2, sticky="ew", padx=PAD_X, pady=PAD_Y)

        self.doublevar_dir_vento = DoubleVar()
        label_dir_vento_ind = Label(root, textvariable=self.doublevar_dir_vento, font=(FONT_NAME, FONT_SIZE, FONT_WEIGHT),
            background="black", foreground="yellow")
        label_dir_vento_ind.grid(row=1, column=3, sticky="ew", padx=PAD_X, pady=PAD_Y)

        self.doublevar_alarme = BooleanVar()
        self.label_alarme_ind = Label(root, textvariable="    ", font=(FONT_NAME, FONT_SIZE, FONT_WEIGHT),
            background="black", foreground="yellow")
        self.label_alarme_ind.grid(row=1, column=4, sticky="ew", padx=PAD_X, pady=PAD_Y)

    def update_values(self, temp, umidade, vel_vento, dir_vento, alarme):
        self.doublevar_temp.set(temp)
        self.doublevar_umidade.set(umidade)
        self.doublevar_vel_vento.set(vel_vento)
        self.doublevar_dir_vento.set(dir_vento)

        if alarme == "ON":
            self.label_alarme_ind.config(background="red", foreground="white")
        else:
            self.label_alarme_ind.config(background="black", foreground="yellow")

    def update_units(self, temp_unidade, umidade_unidade, vel_vento_unidade, dir_vento_unidade):
        self.master.children['!label'].config(text=f"Temp [{temp_unidade}]")
        self.master.children['!label2'].config(text=f"Umidade [{umidade_unidade}]")
        self.master.children['!label3'].config(text=f"Vel. vento [{vel_vento_unidade}]")
        self.master.children['!label4'].config(text=f"Dir. vento [{dir_vento_unidade}]")

def on_message(client, userdata, msg):
    payload = json.loads(msg.payload.decode())
    topic = msg.topic

    if "temperatura" in topic:
        mqtt_data["temp"] = payload["valor"]
        mqtt_data["temp_unidade"] = payload["unidade"]

    elif "umidade" in topic:
        mqtt_data["umidade"] = payload["valor"]
        mqtt_data["umidade_unidade"] = payload["unidade"]

    elif "vento/valocidade" in topic:
        mqtt_data["vel_vento"] = payload["valor"]
        mqtt_data["vel_vento_unidade"] = payload["unidade"]

    elif "vento/direcao" in topic:
        mqtt_data["dir_vento"] = payload["valor"]
        mqtt_data["dir_vento_unidade"] = payload["unidade"]

    elif "atuadores/alerta_vento" in topic:
        mqtt_data["alarme"] = payload["estado"]



mqtt_data = {
    "temp": 0.0,
    "temp_unidade": "Celsius",
    "umidade": 0.0,
    "umidade_unidade": "%",
    "vel_vento": 0.0,
    "vel_vento_unidade": "m/s",
    "dir_vento": 0.0,
    "dir_vento_unidade": "graus",
    "alarme": "OFF"
}

def start_mqtt():
    client = mqtt.Client()
    client.username_pw_set("paulo_vieira", "Facil123")
    client.tls_set()
    client.connect(
        "27d1001a6a3c4e24af157adf5a4d199d.s1.eu.hivemq.cloud",
        8883
    )

    client.subscribe("estacao/meteo01/sensores/#")
    client.subscribe("estacao/meteo01/#")

    client.on_message = on_message

    client.loop_forever()

def direcao_vento(dir_vento: float) -> str:
    '''
    Docstring for direcao_vento

    :param dir_vento: Direção do vento em graus (0 a 360)
    :return: Direção do vento em texto (Norte, Nordeste, Leste,
    '''

    match dir_vento:
        case d if d < 11.25 or d >= 348.75:
            return 'Norte'
        case d if d < 33.75:
            return 'Nordeste'
        case d if d < 56.25:
            return 'Nordeste'
        case d if d < 78.75:
            return 'Leste'
        case d if d < 101.25:
            return 'Leste'
        case d if d < 123.75:
            return 'Sudeste'
        case d if d < 146.25:
            return 'Sudeste'
        case d if d < 168.75:
            return 'Sul'
        case d if d < 191.25:
            return 'Sul'
        case d if d < 213.75:
            return 'Sudoeste'
        case d if d < 236.25:
            return 'Sudoeste'
        case d if d < 258.75:
            return 'Oeste'
        case d if d < 281.25:
            return 'Oeste'
        case d if d < 303.75:
            return 'Noroeste'
        case d if d < 326.25:
            return 'Noroeste'
        case d if d < 348.75:
            return 'Noroeste'
    return 'Indefinido'


def update_ui():

    app_window.update_units(
        temp_unidade=mqtt_data["temp_unidade"],
        umidade_unidade=mqtt_data["umidade_unidade"],
        vel_vento_unidade=mqtt_data["vel_vento_unidade"],
        dir_vento_unidade=mqtt_data["dir_vento_unidade"]
    )

    app_window.update_values(
        temp=mqtt_data["temp"],
        umidade=mqtt_data["umidade"],
        vel_vento=mqtt_data["vel_vento"],
        dir_vento=f"{mqtt_data["dir_vento"]}° ({direcao_vento(mqtt_data['dir_vento'])})",
        alarme=mqtt_data["alarme"]
    )


    root.after(500, update_ui)  # atualiza a cada 500 ms

if __name__ == "__main__":
    app_window = AppWindow(root)

    mqtt_thread = Thread(target=start_mqtt, daemon=True)
    mqtt_thread.start()

    update_ui()
    root.mainloop()
