pkgname = "dart-sass-js"
pkgver = "1.108.1"
pkgrel = 0
hostmakedepends = ["nodejs"]
depends = ["nodejs"]
pkgdesc = "Dart implementation of Sass, compiled to JavaScript"
license = "MIT"
url = "https://github.com/sass/dart-sass"
source = f"https://registry.npmjs.org/sass/-/sass-{pkgver}.tgz"
sha256 = "7239b5374233970a049c51af7175dd3842e708c69cd6716771111c2d164f7d15"


def prepare(self):
    self.do("npm", "install", "--omit=optional", ".", allow_network=True)


def install(self):
    self.install_dir("usr/lib/node_modules/sass")
    self.install_dir("usr/bin")

    self.install_file("sass.js", "usr/lib/node_modules/sass", mode=0o755)
    self.install_link("usr/bin/sass", "../lib/node_modules/sass/sass.js")

    self.install_file("sass.*.js", "usr/lib/node_modules/sass", glob=True)
    self.install_file("sass.*.cjs", "usr/lib/node_modules/sass", glob=True)
    self.install_files("node_modules", "usr/lib/node_modules/sass")

    self.install_license("LICENSE")
