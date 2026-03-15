import sys
import subprocess


def run_behave(args):

    cmd = "behave " + args

    print("\nRunning:", cmd)

    result = subprocess.run(cmd, shell=True)

    if result.returncode != 0:
        sys.exit(1)


def run_execution_order():

    subprocess.run(
        "python ExecutionOrder.py",
        shell=True
    )


def main():

    print("=== MAIN RUNNER ===")

    if len(sys.argv) > 1:

        arg = sys.argv[1]

        if arg == "full":

            run_execution_order()

        else:

            run_behave(f"--tags=@{arg}")

    else:

        run_behave("")


if __name__ == "__main__":
    main()