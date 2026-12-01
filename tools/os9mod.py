"""OS-9/68K module parsing."""
import struct


class Module:
    def __init__(self, data, base):
        self.data = data
        self.base = base
        assert data[0:2] == b'\x4a\xfc'
        (self.size, self.owner, self.nameoff) = struct.unpack('>III', data[4:16])
        (self.access, self.typelang, self.attrrev, self.edition) = struct.unpack('>HBBH', data[16:22])
        (self.execoff, self.excptoff, self.memsize, self.stacksize,
         self.idataoff, self.irefsoff) = struct.unpack('>IIIIII', data[0x30:0x48])
        e = data.index(b'\0', self.nameoff)
        self.name = data[self.nameoff:e].decode('latin-1')
        self.data = data[:self.size]

    def w(self, off):
        return struct.unpack('>H', self.data[off:off + 2])[0]

    def l(self, off):
        return struct.unpack('>I', self.data[off:off + 4])[0]

    # Initialized data kept in a separate data module ("<program>_data", as in
    # NFL Instant Replay): the program F$Loads it at start-up, copies the idata
    # block that the module's offset 0x30 points to, and applies the irefs that
    # follow it.  set_idata_module() makes idata()/irefs() read from there.
    ext = None

    def set_idata_module(self, data):
        o = struct.unpack('>I', data[0x30:0x34])[0]
        self.ext = (data, o)

    def idata(self):
        """returns (data_offset, bytes) for initialized data"""
        d, o = self.ext if self.ext else (self.data, self.idataoff)
        doff, cnt = struct.unpack('>II', d[o:o + 8])
        return doff, d[o + 8:o + 8 + cnt]

    def irefs(self):
        """Microware irefs: groups of (hi word, count, offsets...) terminated by 0,0.
        Two tables: code-relative refs then data-relative refs.
        returns (code_refs, data_refs) as lists of data-area offsets"""
        if self.ext:
            d, o = self.ext
            o += 8 + struct.unpack('>I', d[o + 4:o + 8])[0]
            return self._irefs(d, o)
        return self._irefs(self.data, self.irefsoff)

    def _irefs(self, data, o):
        tables = []
        for _ in range(2):
            refs = []
            while True:
                hi, cnt = struct.unpack('>HH', data[o:o + 4])
                o += 4
                if cnt == 0:
                    break
                for _ in range(cnt):
                    lo = struct.unpack('>H', data[o:o + 2])[0]
                    o += 2
                    refs.append((hi << 16) | lo)
            tables.append(refs)
        return tables[0], tables[1]
