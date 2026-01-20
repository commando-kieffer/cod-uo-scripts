import os
import ctypes
import time
import sys
import winreg

##########################################
################ UTILS ###################
##########################################


def register_license_key(license_key: str):
    try:
        hkey = winreg.CreateKeyEx(
            winreg.HKEY_LOCAL_MACHINE,
            "SOFTWARE\\Wow6432Node\\Activision\\Call of Duty United Offensive",
            access = winreg.KEY_SET_VALUE)

        if not hkey:
            print("Une erreur est survenue, veuillez réessayer plus tard.")
            return

        winreg.SetValueEx(hkey, "key", 0, winreg.REG_SZ, license_key.replace("-", ""))

        hkey.Close()

        return True
    except:
        return False


def get_abs_path():
    if getattr(sys, 'frozen', False):
        application_path = os.path.dirname(sys.executable)
    elif __file__:
        application_path = os.path.dirname(__file__)

    return application_path


def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False


##########################################
############ VARS GLOBALES ###############
##########################################


license_keys = [
    "74B3-JN4N-4WT4-WRHN-64BF",
    "BZTZ-UWG7-UNTN-J7RN-BDE5",
    "81C5-AB2T-8ZQ9-ESSE-46TZ",
    "N4XK-7TRU-WRDB-JDUT-C4D4",
    "DUSU-3TSU-GETW-TYHY-7146",
    "BG4N-JKW3-TURD-KZR7-8746",
    "4NBD-JNNK-WH4U-D3ZN-F4E9",
    "B4UU-JHN4-7X4H-ZUXU-9AF8",
    "W7KJ-44J7-XXGX-HGJZ-E84C",
    "4KXX-R3U4-JJ47-KJ7W-74D8",
    "TNK4-K3ZR-ZZB4-UH7B-2DE0",
]



##########################################
############## COMMANDES #################
##########################################


def ck_update_config():
    name = input("Ecrivez votre nom de commando (exemple : Allain) --> ")
    rank = input("Ecrivez votre Grade (exemple : Cadet, Mtl, Mtb, Qm2, Qm1, etc...) --> ")
    troop = input("Ecrivez votre Troop (1, 8, KG, QG) --> ")
    spe = input("Ecrivez votre spé (Fsl, Inf, Tp, Te, Stn, etc...) --> ")

    formatted_name = "^4-[CK]-^7" + rank + "." + name +"^1-" + troop + spe

    user32 = ctypes.windll.user32
    width = str(user32.GetSystemMetrics(0))
    height = str(user32.GetSystemMetrics(1))

    cmd_set_name = 'seta name "{}"'.format(formatted_name)
    cmd_set_width = 'seta r_customwidth "{}"'.format(width)
    cmd_set_height = 'seta r_customheight "{}"'.format(height)

    config_base_file = open("./config_base.ck", "r")
    config_base = config_base_file.read()
    config_base_file.close()

    gfm_config_file = open("./gfm/uoconfig_mp.cfg", "w")

    if gfm_config_file.write(config_base + "\n") == 0:
        print("Une erreur est survenue lors de la configuration, veuillez réessayer plus tard.")

    if gfm_config_file.write("{}\n{}\n{}".format(cmd_set_name, cmd_set_height, cmd_set_width)) == 0:
        print("Une erreur est survenue lors de la configuration, veuillez réessayer plus tard.")

    gfm_config_file.close()

    print("\nConfiguration mise à jour.")

    key = license_keys[0]
    print('\nEnregistrement de la clef d\'activation "{}"'.format(key))

    if register_license_key(key):
        print("\nLa clef a correctement été enregistrée.")
    else:
        print("\nUne erreur est survenue, veuillez réessayer plus tard.")

    print("\nTout a correctement été configuré !")

    return


def ck_launch_game():
    script_directory = get_abs_path()

    ctypes.windll.shell32.ShellExecuteW(
        None,
        u"runas",
        u"cmd.exe",
        u'/k cd ' + script_directory + ' && ' + 'CoDUOMP.exe +set fs_game gfm && exit',
        None,
        1
    )

    return


def ck_launch_game_and_connect():
    script_directory = get_abs_path()

    ctypes.windll.shell32.ShellExecuteW(
        None,
        u"runas",
        u"cmd.exe",
        u'/k cd ' + script_directory + ' && ' + 'CoDUOMP.exe +set fs_game gfm +connect cod.commandokieffer.com && exit',
        None,
        1
    )

    return


def ck_display_keys():
    for key in license_keys:
        print(key)

    return


def ck_set_license_key():
    print("Entrez le numéro de la clef que vous voulez tester.")
    for id, key in enumerate(license_keys):
        print(str(id + 1) + " - " + key)
    

    key_id = input("--> ")
    while (not key_id.isnumeric()):
        key_id = input("Il me faut un nombre...\n--> ")
    
    license_key = license_keys[int(key_id) - 1]

    if register_license_key(license_key):
        print("La clef a correctement été enregistrée.")
    else:
        print("Une erreur est survenue, veuillez réessayer plus tard.")

    return


def ck_help():
    print("Vous trouverez de l'aide sur le forum, aux liens suivants :")
    print("Si vous ne trouvez pas ce que vous cherchez, n'hésitez pas à contacter un membre de l'EM.")
    print("\nInstallation > https://forum.commandokieffer.com/index.php?threads/soir%C3%A9e-sp%C3%A9cial-cod1-uo-et-cod2.2899/")
    print("\nLes spés arme > https://forum.commandokieffer.com/index.php?threads/sp%C3%A9cialisation-armes-cod-uo-et-cod-ii.2252/")

    return


def ck_exit():
    print("Au revoir !")
    time.sleep(0.5)
    exit()



##########################################
################# MAIN ###################
##########################################

commands = [
    [1, "mettre à jour la configuration", ck_update_config],
    [2, "lancer le jeu", ck_launch_game],
    [3, "se connecter au serveur du CK", ck_launch_game_and_connect],
    [4, "afficher les clefs d'activation", ck_display_keys],
    [5, "mettre à jour la clef d'activation", ck_set_license_key],
    [6, "obtenir de l'aide supplémentaire", ck_help],
    [7, "sortir de l'utilitaire", ck_exit]
]


def print_commands():
    for id, text, fn in commands:
        print("|  Entrez le numéro {} pour {}.".format(id, text))
    return


def main():
    print("\n==============================================================")
    print("   Bienvenue dans l'utilitaire CoD: UO du commando Kieffer.")
    print("==============================================================")

    while True:
        print("\n\n")
        print_commands()

        command_id = input("\n--> ")
        while (not command_id.isnumeric()):
            command_id = input("Il me faut un nombre...\n--> ")

        print("")
        id, text, command = commands[int(command_id) - 1]
        command()
        time.sleep(1.5)

if __name__ == "__main__": 
    if is_admin():
        main()
        exit()
    else:
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
    