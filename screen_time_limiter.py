import time
import subprocess
import sys

def get_minutes_from_user():
    """Gets the number of minutes from the user."""
    while True:
        try:
            minutes_str = input("Em quantos minutos devo bloquear a tela e silenciar o som? ")
            minutes = int(minutes_str)
            if minutes > 0:
                return minutes
            else:
                print("Por favor, insira um número positivo de minutos.")
        except ValueError:
            print("Entrada inválida. Por favor, insira um número.")

def countdown(minutes):
    """Displays a countdown for the given number of minutes."""
    seconds = minutes * 60
    print(f"O computador será bloqueado em {minutes} minuto(s). Pressione Ctrl+C para cancelar.")
    
    try:
        while seconds > 0:
            mins, secs = divmod(seconds, 60)
            timer_display = f"Tempo restante: {mins:02d}:{secs:02d}"
            print(timer_display, end="\r")
            time.sleep(1)
            seconds -= 1
    except KeyboardInterrupt:
        print("\nCancelado pelo usuário.")
        sys.exit()


def lock_and_mute_windows():
    """Mutes the system volume and then locks the screen on Windows."""
    print("\nTempo esgotado! Silenciando o volume e bloqueando a tela...")
    try:
        # Mute command using PowerShell to send the 'Mute' media key press
        subprocess.run(
            ["powershell.exe", "-Command", "(New-Object -ComObject WScript.Shell).SendKeys([char]173)"],
            check=True, capture_output=True, text=True
        )
        print("Volume silenciado.")
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"Erro ao silenciar o volume: {e}")
        print("O script continuará para bloquear a tela.")

    try:
        # Lock screen command
        subprocess.run(["rundll32.exe", "user32.dll,LockWorkStation"], check=True)
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"Erro ao bloquear a tela: {e}")


def main():
    """Main function to run the screen time limiter."""
    if sys.platform != "win32":
        print("Este script foi projetado para rodar apenas no Windows.")
        sys.exit()

    print("=" * 30)
    print("  Controle de Tempo de Tela   ")
    print("=" * 30)

    minutes = get_minutes_from_user()
    countdown(minutes)
    lock_and_mute_windows()

if __name__ == "__main__":
    main()
