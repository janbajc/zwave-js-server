import secrets


def key(n_bytes=16):
    return secrets.token_hex(n_bytes).upper()


def main():
    keys = {
        "S0_Legacy": key(),
        "S2_Unauthenticated": key(),
        "S2_Authenticated": key(),
        "S2_AccessControl": key(),
        "S2_Authenticated_LR": key(),
        "S2_AccessControl_LR": key(),
    }

    for name, value in keys.items():
        print(f"{name}={value}")


if __name__ == "__main__":
    main()
