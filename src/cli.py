import cmd
import sys
import time
import random
from src.primality import is_prime

# Colores ANSI estilo "Hacker"
CYAN = "\033[96m"
RED = "\033[91m"
GREEN = "\033[92m"
GRAY = "\033[90m"
RESET = "\033[0m"

BANNER = f"""{CYAN}
██████╗ ██████╗ ██╗███╗   ███╗ █████╗ ██╗         ██████╗ ██████╗ ██████╗ ███████╗
██╔══██╗██╔══██╗██║████╗ ████║██╔══██╗██║        ██╔════╝██╔═══██╗██╔══██╗██╔════╝
██████╔╝██████╔╝██║██╔████╔██║███████║██║  █████╗██║     ██║   ██║██████╔╝█████╗  
██╔═══╝ ██╔══██╗██║██║╚██╔╝██║██╔══██║██║  ╚════╝██║     ██║   ██║██╔══██╗██╔══╝  
██║     ██║  ██║██║██║ ╚═╝ ██║██║  ██║███████╗   ╚██████╗╚██████╔╝██║  ██║███████╗
╚═╝     ╚═╝  ╚═╝╚═╝╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝    ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝
{RESET}
{GRAY}High-Performance Modular Exponentiation Suite{RESET}
{GRAY}Type 'help' or '?' to see available commands.{RESET}
"""

class PrimalConsole(cmd.Cmd):
    intro = BANNER
    prompt = f"[{RED}primal-core{RESET}] > "

    def do_check(self, arg):
        """
        Evaluate if a given integer is prime or composite.
        Usage: check <number>
        Example: check 2147483647
        """
        if not arg.isdigit():
            print(f"{RED}[-] Error: Please provide a valid positive integer.{RESET}")
            return

        n = int(arg)
        print(f"[*] Evaluating: {n}...")
        
        start_time = time.perf_counter()
        result = is_prime(n)
        end_time = time.perf_counter()
        
        status = f"{GREEN}PRIME{RESET}" if result else f"{RED}COMPOSITE{RESET}"
        elapsed_ms = (end_time - start_time) * 1000
        
        print(f"[+] Result: {status}")
        print(f"[+] Execution Time: {elapsed_ms:.4f} ms\n")

    def do_benchmark(self, arg):
        """
        Run a performance benchmark against N random 64-bit integers.
        Usage: benchmark <count>
        Example: benchmark 10000
        """
        if not arg.isdigit() or int(arg) <= 0:
            print(f"{RED}[-] Error: Please provide a valid positive integer for the iteration count.{RESET}")
            return
            
        count = int(arg)
        print(f"\n{GRAY}[*] Initializing benchmark with {count} iterations...{RESET}")
        print(f"{GRAY}[*] Target bound: 64-bit integers (up to 2^64 - 1){RESET}\n")
        
        primes_found = 0
        start_time = time.perf_counter()
        
        # Prueba de estrés masiva
        for _ in range(count):
            test_val = random.randint(2, 2**64 - 1)
            if is_prime(test_val):
                primes_found += 1
                
        end_time = time.perf_counter()
        
        total_time_ms = (end_time - start_time) * 1000
        avg_time_ms = total_time_ms / count
        
        print(f"{CYAN}┌── Benchmark Results ─────────────────────────┐{RESET}")
        print(f"{CYAN}│{RESET} Total Integers Tested: {count:<24} {CYAN}│{RESET}")
        print(f"{CYAN}│{RESET} Primes Discovered:     {primes_found:<24} {CYAN}│{RESET}")
        print(f"{CYAN}│{RESET} Total Execution Time:  {total_time_ms:<10.2f} ms       {CYAN}│{RESET}")
        print(f"{CYAN}│{RESET} Average Time per Test: {GREEN}{avg_time_ms:<10.4f} ms{RESET}       {CYAN}│{RESET}")
        print(f"{CYAN}└──────────────────────────────────────────────┘{RESET}\n")

    def do_exit(self, arg):
        """
        Exit the Primal-Core console.
        Usage: exit
        """
        print(f"\n{GRAY}[*] Shutting down Primal-Core...{RESET}")
        return True
        
    def do_quit(self, arg):
        """Alias for exit"""
        return self.do_exit(arg)

    def default(self, line):
        print(f"{RED}[-] Unknown command: {line}. Type 'help' to see available commands.{RESET}")

def main():
    try:
        PrimalConsole().cmdloop()
    except KeyboardInterrupt:
        print(f"\n{GRAY}[*] Shutting down Primal-Core...{RESET}")
        sys.exit(0)

if __name__ == "__main__":
    main()
