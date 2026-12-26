CC ?= gcc
CFLAGS ?= -O2 -Wall -Wextra -D_FORTIFY_SOURCE=3 -fstack-protector-strong
LDLIBS = -lseccomp -lselinux -ldl
HARDEN = -fPIE -pie -Wl,-z,now,-z,relro,-z,noexecstack
DESTDIR ?=
PREFIX = /usr

.PHONY: all check install clean
all: build/personaforge build/personaforge-plasma build/personaforge.pp

build:
	mkdir -p $@

build/personaforge: launcher.c | build
	$(CC) $(CPPFLAGS) $(CFLAGS) $< $(LDFLAGS) $(HARDEN) $(LDLIBS) -o $@

build/personaforge-plasma: plasma.c | build
	$(CC) $(CPPFLAGS) $(CFLAGS) $< $(LDFLAGS) $(HARDEN) -lselinux -o $@

build/personaforge.pp: selinux/personaforge.te selinux/personaforge.fc | build
	checkmodule -M -m -o build/personaforge.mod $<
	semodule_package -o $@ -m build/personaforge.mod -f selinux/personaforge.fc

build/test-filter: tests/filter.c launcher.c | build
	$(CC) $(CPPFLAGS) $(CFLAGS) $< $(LDFLAGS) $(HARDEN) $(LDLIBS) -o $@

check: all build/test-filter
	desktop-file-validate resources/personaforge.desktop
	./build/test-filter
	python3 -B -m unittest discover -s tests -v

install: all
	install -Dm755 build/personaforge-plasma $(DESTDIR)$(PREFIX)/libexec/personaforge-plasma
	install -Dm755 build/personaforge $(DESTDIR)$(PREFIX)/bin/personaforge
	install -Dm644 build/personaforge.pp $(DESTDIR)$(PREFIX)/share/selinux/packages/targeted/personaforge.pp
	install -Dm644 -t $(DESTDIR)$(PREFIX)/share/personaforge/personaforge personaforge/*.py personaforge/us_locations.tsv personaforge/style.css
	install -Dm644 -t $(DESTDIR)$(PREFIX)/share/personaforge/personaforge/birthplaces personaforge/birthplaces/*.tsv
	install -Dm644 resources/personaforge.desktop $(DESTDIR)$(PREFIX)/share/applications/personaforge.desktop
	install -Dm644 resources/personaforge.svg $(DESTDIR)$(PREFIX)/share/icons/hicolor/scalable/apps/personaforge.svg

clean:
	rm -rf build
