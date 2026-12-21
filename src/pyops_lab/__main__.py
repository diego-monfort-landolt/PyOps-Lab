import argparse

from pyops_lab.health import check_disk_usage


def main():
    parser = argparse.ArgumentParser(
        prog="pyops-lab",
        description="PyOps Lab - Python Automation Toolkit"
    )

    parser.add_argument(
        "--version",
        action="version",
        version="PyOps Lab 0.1.0"
    )

    subparsers = parser.add_subparsers(dest="command")

    health_parser = subparsers.add_parser(
        "health",
        help="Check simulated disk usage"
    )

    health_parser.add_argument(
        "--disk",
        type=int,
        required=True,
        help="Simulated disk usage percentage (0-100)"
    )

    args = parser.parse_args()

    if args.command == "health":
        try:
            status = check_disk_usage(args.disk)
        except ValueError as error:
            parser.error(str(error))

        print(f"Disk usage: {args.disk}%")
        print(f"Status: {status}")


if __name__ == "__main__":
    main()