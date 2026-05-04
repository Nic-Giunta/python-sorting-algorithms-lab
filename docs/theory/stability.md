# Stability

A stable sort preserves the relative order of records whose keys compare equal. Stability is critical when sorting by multiple keys in stages, for example sorting first by secondary key and then by primary key.

Stable algorithms in this repository include insertion sort, merge sort, TimSort, counting sort, radix sort, strand sort, and RunDetectionHybridSort. Some algorithms are theoretically stable only when implemented carefully; the metadata reflects the implementation in this repository.
