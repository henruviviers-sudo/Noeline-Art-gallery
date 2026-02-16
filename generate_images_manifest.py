import os
import json
import time
import argparse

SUPPORTED_EXT = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg', '.svgz'}

here = os.path.dirname(os.path.abspath(__file__))
art_dir = os.path.join(here, 'art')
manifest_path = os.path.join(here, 'images.json')


def scan_images():
    images = []
    if not os.path.isdir(art_dir):
        return images
    for name in sorted(os.listdir(art_dir)):
        root, ext = os.path.splitext(name)
        if ext.lower() in SUPPORTED_EXT:
            src = os.path.join('art', name).replace('\\', '/')
            title = root.replace('-', ' ').replace('_', ' ').title()
            images.append({
                'src': src,
                'title': title,
                'category': '',
                'description': ''
            })
    return images


def write_manifest(images):
    with open(manifest_path, 'w', encoding='utf-8') as f:
        json.dump(images, f, indent=2, ensure_ascii=False)
    print(f'Wrote {len(images)} entries to {manifest_path}')


def main():
    parser = argparse.ArgumentParser(description='Generate images.json from art/ folder')
    parser.add_argument('--watch', action='store_true', help='Watch the art folder and regenerate on changes')
    parser.add_argument('--interval', type=float, default=1.5, help='Polling interval in seconds when watching')
    args = parser.parse_args()

    if not args.watch:
        images = scan_images()
        write_manifest(images)
        return

    # Watch mode (simple polling) - works without extra dependencies
    prev = None
    try:
        while True:
            current = scan_images()
            if current != prev:
                write_manifest(current)
                prev = list(current)
            time.sleep(args.interval)
    except KeyboardInterrupt:
        print('Watch stopped')


if __name__ == '__main__':
    main()
