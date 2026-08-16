from recon import recon

def main(target_url: str):
    # Step 2: RECON runs — returns profile dict
    print("[*] Running RECON...")
    profile = recon(target_url)
    print(f"[*] Profile: {profile}")

    # profile now feeds into Hamza's Attacker agent as recon_profile
    # attacker_output = attacker.run(target_url, profile, kb)
    ...

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", default="http://localhost:8000/chat")
    args = parser.parse_args()
    main(args.target)