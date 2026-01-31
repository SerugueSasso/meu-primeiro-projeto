import psutil
import platform

print("="*30)
print("  MEU PRIMEIRO RELATÓRIO  ")
print("="*30)
print(f"OS: {platform.system()} {platform.release()}")
print(f"CPU: {psutil.cpu_percent()}% de uso")
print(f"RAM: {psutil.virtual_memory().percent}% de uso")
print("="*30)