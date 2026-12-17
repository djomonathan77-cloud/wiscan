#!/usr/bin/env python3 



import os
from rich.console import Console
import argparse
from scapy.all import Ether , ARP , IP , ICMP , srp , sr1
import ipaddress


console = Console()

def mode_root() :

	if os.getuid() != 0 :

		console.print(f"[[bold yellow]![/]] [bold yellow]Vous devez être administrateur !!![/]")
		
		return False

def logo() :

	console.print(rf"""[bold green]
 █████   ███   █████  ███   █████████                               
░░███   ░███  ░░███  ░░░   ███░░░░░███                              
 ░███   ░███   ░███  ████ ░███    ░░░   ██████   ██████   ████████  
 ░███   ░███   ░███ ░░███ ░░█████████  ███░░███ ░░░░░███ ░░███░░███ 
 ░░███  █████  ███   ░███  ░░░░░░░░███░███ ░░░   ███████  ░███ ░███ 
  ░░░█████░█████░    ░███  ███    ░███░███  ███ ███░░███  ░███ ░███ 
    ░░███ ░░███      █████░░█████████ ░░██████ ░░████████ ████ █████
     ░░░   ░░░      ░░░░░  ░░░░░░░░░   ░░░░░░   ░░░░░░░░ ░░░░ ░░░░░ 
[/]
{"="*72}
       	[bold blue]v1.5[/]		                             [bold red]By Horus[/]
	""")
	
def main() :
	
	logo()
					
<<<<<<< HEAD
	parse = argparse.ArgumentParser(description = f"WiScan (WIFI-SCANNER) est un scanner reseau permettant de decouvrir les hotes actifs sur un reseau. Actuellement en version v1.5,cette version permet desormais de decouvrir les IP locales, les MAC de chaque hôtes actifs et leurs OS.")
=======
	parse = argparse.ArgumentParser(description = f"WiScan (WIFI-SCANNER) est un scanner reseau permettant de decouvrir les hotes actifs sur un reseau. Actuellement en version [bold red]v1.5[/],cette version permet desormais de decouvrir les IP locales, les MAC de chaque hôtes actifs et leurs OS.")
>>>>>>> 6f79456166bf744968221297d55de6e670484c0c

	parse.add_argument("-r","--reseau",help="Le reseau a scanner" , required = True , type=str)

	parse.add_argument("-i","--inter", metavar = "I-FACE" , help="Interface a utiliser (wlan0 par défaut)" , type=str , default = "wlan0")

	arguments_utilisateur = parse.parse_args()

	plage_reseau = arguments_utilisateur.reseau

	interface_reseau = arguments_utilisateur.inter
	
	if mode_root() is False :
	
		return None
	try :

		ipaddress.IPv4Network(plage_reseau , strict = False)

	except ValueError:

		console.print(f"[[bold red]![/]] Veuillez entrer une plage de reseau valide !")
			
		return None	

	paquet_couche_2 = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=plage_reseau)

	with console.status("[bold green]Scan des appareils actifs...[/]", spinner="line"):
		
		reponse , non_reponse = srp(paquet_couche_2 , verbose = 0 ,timeout = 1  , iface = interface_reseau)
		
		for envoi , reception in reponse :
			
			IP_TROUVEE = reception.psrc

			MAC = reception.hwsrc
	
			paquet_couche_3 = IP(dst = str(IP_TROUVEE)) / ICMP()
	
			reponse = sr1(paquet_couche_3 , timeout = 2 , verbose =0)
	
			if reponse :
		
				TTL = reponse[IP].ttl
				
				OS = ""
				
				if TTL <= 64 :
					
					OS = "Linux/MacOs"

				elif TTL <= 128 :	
			
					OS = "Windows"
				
				elif TTL <= 255 :
			
					OS = "Cisco"
					
				console.print(f"IP : [bold cyan]{IP_TROUVEE}[/] | MAC : [bold purple]{MAC}[/] | OS : [bold yellow]{OS}[/]")

			else: 
		
				print(f"IP : [bold cyan]{IP_TROUVEE}[/] | MAC : [bold purple]{MAC}[/]")
		
if __name__ == "__main__" :

	main()
