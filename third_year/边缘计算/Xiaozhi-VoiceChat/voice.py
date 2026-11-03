"""Windows helpers for official Xiaozhi ESP32 firmware; no cloud proxy needed."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import urllib.error
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parent
API = 'https://api.github.com/repos/78/xiaozhi-esp32/releases'


def request(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Xiaozhi-VoiceChat'})
    return urllib.request.urlopen(req, timeout=60)


def release(tag):
    suffix = '/latest' if tag == 'latest' else '/tags/' + tag
    with request(API + suffix) as response:
        return json.load(response)


def fetch(args):
    info = release(args.tag)
    assets = info.get('assets', [])
    print('Release:', info['tag_name'])
    candidates = [a for a in assets if 'bread-compact-wifi' in a['name']]
    if not args.asset:
        for asset in candidates:
            print(asset['name'], asset['size'], 'bytes')
        print('Select the exact asset for your OLED and rerun with --asset NAME.')
        return
    selected = next((a for a in assets if a['name'] == args.asset), None)
    if selected is None:
        raise ValueError('Asset does not exist in this release. Run fetch without --asset.')
    if args.asset != Path(args.asset).name or '/' in args.asset or '\\' in args.asset:
        raise ValueError('Invalid asset filename')
    dest = ROOT / 'firmware' / info['tag_name']
    dest.mkdir(parents=True, exist_ok=True)
    output = dest / args.asset
    if output.exists():
        raise ValueError('File already exists; use it or remove it manually before retrying.')
    partial = output.with_suffix(output.suffix + '.part')
    digest = hashlib.sha256()
    with request(selected['browser_download_url']) as response, partial.open('wb') as stream:
        while block := response.read(1024 * 1024):
            stream.write(block)
            digest.update(block)
    actual = 'sha256:' + digest.hexdigest()
    if selected.get('digest') and selected['digest'] != actual:
        partial.unlink()
        raise ValueError('Release digest mismatch; download removed.')
    partial.replace(output)
    metadata = {'release': info['tag_name'], 'url': selected['browser_download_url'],
                'sha256': digest.hexdigest(), 'github_digest': selected.get('digest')}
    output.with_suffix(output.suffix + '.json').write_text(
        json.dumps(metadata, indent=2), encoding='utf-8')
    print(output)
    if zipfile.is_zipfile(output):
        with zipfile.ZipFile(output) as archive:
            print('Archive files (not extracted):')
            for name in archive.namelist():
                print(' ', name)
    print('Check the release instructions before flashing. Do not flash a ZIP directly.')


def serial_module():
    try:
        import serial
        return serial
    except ImportError as exc:
        raise ValueError('Run setup.ps1 first to install pyserial and esptool.') from exc


def ports(_args):
    serial_module()
    from serial.tools.list_ports import comports
    items = list(comports())
    for port in items:
        print(port.device, port.description, port.hwid)
    if not items:
        print('No serial port found. Check USB data cable, driver and board power.')


def monitor(args):
    serial = serial_module()
    print('Ctrl+C to stop. Close other serial monitors before use.')
    # Set control lines before opening to avoid an intentional board reset.
    with serial.Serial(port=None, baudrate=args.baud, timeout=0.5) as conn:
        conn.dtr = False
        conn.rts = False
        conn.port = args.port
        conn.open()
        while True:
            data = conn.read(conn.in_waiting or 1)
            if data:
                sys.stdout.buffer.write(data)
                sys.stdout.buffer.flush()


def flash(args):
    image = Path(args.image).resolve()
    if not image.is_file() or image.suffix.lower() != '.bin':
        raise ValueError('Expected an existing .bin file, not a ZIP.')
    if not args.merged:
        raise ValueError('Only merged firmware is supported. Confirm its release notes, then add --merged.')
    if args.offset != '0x0':
        raise ValueError('This helper supports merged firmware at 0x0 only.')
    cmd = [sys.executable, '-m', 'esptool', '--chip', 'esp32s3', '--port', args.port,
           '--baud', str(args.baud), 'write_flash', args.offset, str(image)]
    print(subprocess.list2cmdline(cmd))
    if not args.execute:
        print('Preview only. Add --execute to write the firmware to your board.')
        return
    subprocess.run(cmd, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('fetch', help='List/download official release assets')
    p.add_argument('--tag', default='latest')
    p.add_argument('--asset')
    p.set_defaults(run=fetch)
    p = sub.add_parser('ports', help='List connected serial ports')
    p.set_defaults(run=ports)
    p = sub.add_parser('monitor', help='View serial output locally; may contain private data')
    p.add_argument('--port', required=True)
    p.add_argument('--baud', type=int, default=115200)
    p.set_defaults(run=monitor)
    p = sub.add_parser('flash', help='Preview or flash confirmed merged ESP32-S3 firmware')
    p.add_argument('--port', required=True)
    p.add_argument('--image', required=True)
    p.add_argument('--baud', type=int, default=460800)
    p.add_argument('--offset', default='0x0')
    p.add_argument('--merged', action='store_true')
    p.add_argument('--execute', action='store_true')
    p.set_defaults(run=flash)
    args = parser.parse_args()
    try:
        args.run(args)
    except KeyboardInterrupt:
        return 130
    except (ValueError, OSError, urllib.error.URLError, subprocess.CalledProcessError) as exc:
        print('ERROR:', exc, file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
