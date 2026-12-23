"""Use exactly the same feature extractor with the schema-specific candidate locator."""
from pathlib import Path
import sys
from photos import load,spans
from extract import extract
if __name__=='__main__':extract(*map(Path,sys.argv[1:]),loader=load,locator=spans,prefix='photo_')
