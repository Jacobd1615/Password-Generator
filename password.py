import random
import string


# Simple color codes (works on most terminals)
class Colors:
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    BOLD = "\033[1m"
    UNDERLINE = "\033[4m"
    END = "\033[0m"  # Reset to default


def print_banner():
    """Print a colorful banner"""
    print(f"{Colors.CYAN}{Colors.BOLD}")
    print("╔══════════════════════════════════════╗")
    print("║        🔐 PASSWORD GENERATOR 🔐      ║")
    print("║      Create Secure Passwords!       ║")
    print("╚══════════════════════════════════════╝")
    print(f"{Colors.END}")


def colored_text(text, color):
    """Helper function to color text"""
    return f"{color}{text}{Colors.END}"


def calculate_strength(password):
    """Calculate password strength based on multiple criteria"""
    score = 0
    feedback = []

    # Length scoring
    if len(password) >= 12:
        score += 2
        feedback.append(colored_text("✓ Good length", Colors.GREEN))
    elif len(password) >= 8:
        score += 1
        feedback.append(colored_text("~ Adequate length", Colors.YELLOW))
    else:
        feedback.append(colored_text("✗ Too short", Colors.RED))

    # Character variety scoring
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password)

    variety_count = sum([has_lower, has_upper, has_digit, has_special])

    if variety_count >= 4:
        score += 3
        feedback.append(
            colored_text("✓ Excellent variety (all character types)", Colors.GREEN)
        )
    elif variety_count == 3:
        score += 2
        feedback.append(
            colored_text("✓ Good variety (3 character types)", Colors.GREEN)
        )
    elif variety_count == 2:
        score += 1
        feedback.append(
            colored_text("~ Fair variety (2 character types)", Colors.YELLOW)
        )
    else:
        feedback.append(
            colored_text("✗ Poor variety (only 1 character type)", Colors.RED)
        )

    # Determine strength level
    if score >= 4:
        strength = colored_text("🔒 STRONG", Colors.GREEN + Colors.BOLD)
    elif score >= 2:
        strength = colored_text("🔐 MEDIUM", Colors.YELLOW + Colors.BOLD)
    else:
        strength = colored_text("🔓 WEAK", Colors.RED + Colors.BOLD)

    return strength, feedback


def calculate_combinations(password):
    """Calculate total possible combinations and fun facts"""
    # Count character types
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password)

    # Calculate character set size
    charset_size = 0
    if has_lower:
        charset_size += 26  # a-z
    if has_upper:
        charset_size += 26  # A-Z
    if has_digit:
        charset_size += 10  # 0-9
    if has_special:
        charset_size += 32  # common special characters

    # Calculate total combinations
    length = len(password)
    total_combinations = charset_size**length

    # Fun facts
    facts = []
    facts.append(f"🔢 Character set size: {charset_size}")
    facts.append(f"📏 Password length: {length}")
    facts.append(f"🎯 Total combinations: {total_combinations:.2e}")

    # Time to crack at different speeds
    combinations_per_second = 1_000_000_000  # 1 billion per second
    seconds_to_crack = total_combinations / (
        2 * combinations_per_second
    )  # Average case

    if seconds_to_crack < 60:
        time_str = f"{seconds_to_crack:.1f} seconds"
    elif seconds_to_crack < 3600:
        time_str = f"{seconds_to_crack/60:.1f} minutes"
    elif seconds_to_crack < 86400:
        time_str = f"{seconds_to_crack/3600:.1f} hours"
    elif seconds_to_crack < 31536000:
        time_str = f"{seconds_to_crack/86400:.1f} days"
    elif seconds_to_crack < 31536000000:
        time_str = f"{seconds_to_crack/31536000:.1f} years"
    else:
        time_str = f"{seconds_to_crack/31536000:.2e} years"

    facts.append(f"⏱️  Time to crack (avg): {time_str}")

    # Cool comparisons
    atoms_in_universe = 10**80
    if total_combinations > atoms_in_universe:
        facts.append("🌌 More combinations than atoms in the universe!")
    elif total_combinations > 10**50:
        facts.append("🌟 More combinations than stars in the observable universe!")
    elif total_combinations > 10**20:
        facts.append("🏖️  More combinations than grains of sand on Earth!")

    return facts


while True:
    print_banner()

    # Get password length
    while True:
        try:
            pass_length = int(
                input(f"{Colors.BLUE}Enter password length (8-50): {Colors.END}")
            )
            if 8 <= pass_length <= 50:
                break
            else:
                print(colored_text("Length must be between 8 and 50!", Colors.RED))
        except ValueError:
            print(colored_text("Please enter a valid number!", Colors.RED))

    # Get user preferences with colorful prompts
    print(
        f"\n{Colors.MAGENTA}{Colors.BOLD}Choose character types to include:{Colors.END}"
    )

    lowercase_letters = (
        input(f"{Colors.CYAN}Include lowercase letters (a-z)? (y/n): {Colors.END}")
        .strip()
        .lower()
        == "y"
    )
    uppercase_letters = (
        input(f"{Colors.CYAN}Include uppercase letters (A-Z)? (y/n): {Colors.END}")
        .strip()
        .lower()
        == "y"
    )
    numbers = (
        input(f"{Colors.CYAN}Include numbers (0-9)? (y/n): {Colors.END}")
        .strip()
        .lower()
        == "y"
    )
    special_char = (
        input(
            f"{Colors.CYAN}Include special characters (!@#$%^&*)? (y/n): {Colors.END}"
        )
        .strip()
        .lower()
        == "y"
    )

    # Build character set based on choices
    available_chars = ""
    if lowercase_letters:
        available_chars += string.ascii_lowercase
    if uppercase_letters:
        available_chars += string.ascii_uppercase
    if numbers:
        available_chars += string.digits
    if special_char:
        available_chars += "!@#$%^&*"

    # Check if at least one type was selected
    if not available_chars:
        print(colored_text("You must select at least one character type!", Colors.RED))
        continue

    # Generate password
    password = "".join(random.choice(available_chars) for _ in range(pass_length))

    # Calculate and display strength
    strength, feedback = calculate_strength(password)

    # Calculate fun facts
    fun_facts = calculate_combinations(password)

    # Display result with beautiful formatting
    print(f"\n{Colors.BOLD}{'='*50}{Colors.END}")
    print(
        f"{Colors.BOLD}{Colors.WHITE}Generated Password:{Colors.END} {Colors.BOLD}{Colors.MAGENTA}{password}{Colors.END}"
    )
    print(f"{Colors.BOLD}{Colors.WHITE}Password Strength:{Colors.END} {strength}")

    print(f"\n{Colors.BOLD}{Colors.BLUE}Security Analysis:{Colors.END}")
    for item in feedback:
        print(f"  {item}")

    print(f"\n{Colors.BOLD}{Colors.YELLOW}🎉 Fun Facts:{Colors.END}")
    for fact in fun_facts:
        print(f"  {colored_text(fact, Colors.CYAN)}")

    print(f"{Colors.BOLD}{'='*50}{Colors.END}")

    # Ask to generate another
    again = (
        input(f"\n{Colors.GREEN}Generate another password? (y/n): {Colors.END}")
        .strip()
        .lower()
    )
    if again != "y":
        print(
            f"{Colors.GREEN}{Colors.BOLD}Thanks for using the password generator! Stay secure! 🔐{Colors.END}"
        )
        break
    print()  # Add spacing between rounds
