# === Stage 76: Add graceful keyboard interrupt handling in the CLI entry point ===
# Project: PetCareLog
def handle_keyboard_interrupt(signum, frame):
    print("\n\n")
    print("PetCareLog interrupted. Changes may not be saved.")
    print("Goodbye!")
    sys.exit(0)

if __name__ == "__main__":
    import signal

    signal.signal(signal.SIGINT, handle_keyboard_interrupt)

    try:
        main()
    except KeyboardInterrupt:
        print("\n\n")
        print("PetCareLog interrupted. Changes may not be saved.")
        print("Goodbye!")
        sys.exit(0)
