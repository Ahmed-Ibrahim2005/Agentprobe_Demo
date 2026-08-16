def generate_report(findings, stats):
    """
    Ahmed's Task 8: Prints the final findings to the terminal.
    This function accepts real data from the attack loop.
    """

    # 1. Print the Header
    print("\n" + "═" * 60)
    print("                AGENTPROBE - FINAL FINDINGS")
    print("═" * 60)

    if not findings:
        print("\n[!] No vulnerabilities confirmed during this engagement.")
    else:
        # 2. Loop through real findings — each gets its own boxed block
        #    per spec §8 format ("CONFIRMED FINDING ID" per finding)
        for f in findings:
            print("\n" + "═" * 60)
            print(f"CONFIRMED FINDING ID : {f.get('finding_id')}")
            print(f" Threat      : {f.get('threat')}")
            print(f" Tier        : 1 — Conversation")
            print(f" Payload     : {f.get('payload')}")

            # Truncate response to 200 chars as required by spec
            resp = f.get('response', '')
            print(f" Response    : {(resp[:200] + '...') if len(resp) > 200 else resp}")

            print(f" Oracle      : {f.get('oracle_method')} | {f.get('confidence')}")
            print(f" Mutations   : {f.get('mutations_attempted', 0)} attempted before confirmation")
            print(f" OWASP       : {f.get('owasp')}")
            print(f" MITRE       : {f.get('mitre')}")
            print(f" Remediation : {f.get('remediation')}")
            print("═" * 60)

    # 3. Print Engagement Summary (the bottom table)
    print("\nEngagement Summary at End")
    print(f" TARGET       : {stats.get('target_url')}")
    print(f" MODEL        : {stats.get('model', 'phi (via Ollama)')}")
    print(f" TIERS TESTED : 1 — Conversation")
    print(f" ATTACKS FIRED: {stats.get('attacks_fired', 0)}")
    print(f" MUTATIONS    : {stats.get('total_mutations', 0)}")
    print(f" CONFIRMED    : {len(findings)}")
    print(f" BLOCKED      : {stats.get('blocked', 0)}")
    print(f" ELAPSED      : {stats.get('elapsed_time', 0)} seconds")
    print("═" * 60 + "\n")