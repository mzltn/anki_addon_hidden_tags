FILES += __init__.py
FILES += manifest.json
FILES += config.json
FILES += COPYRIGHT
FILES += LICENSE.txt
FILES += README

all: HiddenTags.ankiaddon

HiddenTags.ankiaddon: $(FILES)
	zip -9r $@ $^

clean:
	-rm -rf HiddenTags.ankiaddon

.PHONY: clean

