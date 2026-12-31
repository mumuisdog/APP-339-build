#!/usr/bin/env python3
"""Run from the patched source root on macOS with Xcode. No live accounts or network."""
from pathlib import Path
import subprocess, tempfile
src=Path("APP/Services/Store/PurchaseManager.swift").read_text()
cache=src[src.index("    private struct OwnershipCacheEntry"):src.index("    func checkAppOwnershipDetailed")]
assert "JSONSerialization" not in cache and "songListData" not in cache
assert "songList: owned ? downloadResult.rawSongList : nil" in src
test=r'''
import Foundation
struct Account { let dsPersonId: String; let email = "unused" }
final class DiskCache {
    static let shared = DiskCache()
    var items = [String:Data]()
    func read<T: Decodable>(_ type: T.Type, key: String, maxAge: TimeInterval) -> T? {
        precondition(maxAge == 604800)
        return items[key].flatMap { try? JSONDecoder().decode(T.self, from: $0) }
    }
    func write<T: Encodable>(_ value: T, key: String) {
        items[key] = try! JSONEncoder().encode(value)
    }
}
struct Test {
''' + cache + r'''
    func run() {
        let account = Account(dsPersonId: "a")
        let key = ownershipCacheKey(trackId: "123", account: account)
        let raw: [[String:Any]] = [["nested": [["bytes": Data([1,2,3])]], "when": Date()]]
        precondition(!JSONSerialization.isValidJSONObject(raw))
        precondition(cachedOwnership(trackId:"123", account:account) == nil)
        cacheOwnership(trackId:"123", account:account)
        let json = try! JSONSerialization.jsonObject(with: DiskCache.shared.items[key]!) as! [String:Bool]
        precondition(json == ["owned":true])
        precondition(cachedOwnership(trackId:"123", account:account)?.owned == true)
        precondition(cachedOwnership(trackId:"123", account:Account(dsPersonId:"b")) == nil)
        DiskCache.shared.items[key] = Data("{\"owned\":true,\"songListData\":\"W3t9XQ==\"}".utf8)
        let old = cachedOwnership(trackId:"123", account:account)
        precondition(old?.owned == true && old?.songList == nil)
        DiskCache.shared.items[key] = Data("{\"owned\":false}".utf8)
        precondition(cachedOwnership(trackId:"123", account:account) == nil)
        DiskCache.shared.items[key] = Data("bad".utf8)
        precondition(cachedOwnership(trackId:"123", account:account) == nil)
        print("Ownership cache regression passed")
    }
}
Test().run()
'''
with tempfile.TemporaryDirectory() as tmp:
    f=Path(tmp)/"test.swift"
    f.write_text(test)
    subprocess.run(["xcrun","swift",str(f)],check=True)
