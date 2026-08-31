import argparse
import core

def main():
    ap = argparse.ArgumentParser()
    subparser = ap.add_subparsers(dest="command", required=True)

    enc_parser = subparser.add_parser("encode", help="encode txt in img")
    enc_parser.add_argument("image_path", help="path to img")
    enc_parser.add_argument("secret_path", help="data to include into img")
    enc_parser.add_argument("output_path", help="path to output")

    dec_parser = subparser.add_parser("decode", help="decode txt from img")
    dec_parser.add_argument("image_path", help="path to img")
    dec_parser.add_argument("output_path", help="path to output")

    args = ap.parse_args()

    if args.command == "encode":
        core.encode(args.image_path, args.secret_path, args.output_path)
        print(f"Saved encoded image to: {args.output_path}")
    elif args.command == "decode":
        core.decode(args.image_path, args.output_path)
        print(f"Extracted secret to: {args.output_path}")



if __name__ == "__main__":
    main()