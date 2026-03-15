import os
import subprocess


def run_command(cmd):

    print("\nRunning:", cmd)
    result = subprocess.run(cmd, shell=True)

    if result.returncode != 0:
        print("Command failed")
        exit(1)


def main():

    print("=== Execution Order Start ===")

    # Run component tests
    run_command(
        "behave --tags=@component"
    )

    # Run product tests
    run_command(
        "behave --tags=@product"
    )

    # Run POM tests
    run_command(
        "behave --tags=@pom"
    )

    print("=== Execution Finished ===")


if __name__ == "__main__":
    main()