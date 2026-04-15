#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
语块收集器
帮助收集、整理、复习语块
"""

import json
from datetime import datetime, timedelta

class ChunkCollector:
    def __init__(self, filepath="chunks.json"):
        self.filepath = filepath
        self.chunks = self._load()
    
    def _load(self):
        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return []
    
    def _save(self):
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump(self.chunks, f, ensure_ascii=False, indent=2)
    
    def add(self, phrase, sentence, meaning, scene, synonyms=None, my_sentence=None):
        """添加语块"""
        chunk = {
            "phrase": phrase,
            "sentence": sentence,
            "meaning": meaning,
            "scene": scene,
            "synonyms": synonyms or [],
            "my_sentence": my_sentence,
            "added_at": datetime.now().isoformat(),
            "review_count": 0,
            "next_review": (datetime.now() + timedelta(days=1)).isoformat()
        }
        self.chunks.append(chunk)
        self._save()
        print(f"✅ 已添加语块：{phrase}")
    
    def list_all(self):
        """列出所有语块"""
        print("\n" + "=" * 50)
        print("语块列表")
        print("=" * 50)
        for i, chunk in enumerate(self.chunks, 1):
            print(f"\n{i}. {chunk['phrase']}")
            print(f"   含义：{chunk['meaning']}")
            print(f"   场景：{chunk['scene']}")
            print(f"   原句：{chunk['sentence']}")
            if chunk['my_sentence']:
                print(f"   我的例句：{chunk['my_sentence']}")
    
    def review(self):
        """获取待复习语块"""
        now = datetime.now()
        to_review = [
            c for c in self.chunks 
            if datetime.fromisoformat(c['next_review']) <= now
        ]
        
        if not to_review:
            print("\n✨ 暂无待复习语块！")
            return
        
        print("\n" + "=" * 50)
        print(f"待复习语块 ({len(to_review)}个)")
        print("=" * 50)
        
        for i, chunk in enumerate(to_review, 1):
            print(f"\n【{i}/{len(to_review)}】")
            print(f"语块：{chunk['phrase']}")
            input("按回车显示含义...")
            print(f"含义：{chunk['meaning']}")
            print(f"原句：{chunk['sentence']}")
            
            # 更新复习记录
            chunk['review_count'] += 1
            # 间隔：1天 → 3天 → 7天 → 14天 → 30天
            intervals = [1, 3, 7, 14, 30]
            interval = intervals[min(chunk['review_count'], len(intervals)-1)]
            chunk['next_review'] = (datetime.now() + timedelta(days=interval)).isoformat()
            
            input("按回车继续...")
        
        self._save()
        print("\n✅ 复习完成！")
    
    def export_card(self, index):
        """导出记忆卡片"""
        if 0 < index <= len(self.chunks):
            chunk = self.chunks[index - 1]
            print("\n" + "=" * 50)
            print("记忆卡片")
            print("=" * 50)
            print(f"""
┌─────────────────────────────────────────┐
│ 语块：{chunk['phrase']:<30}│
├─────────────────────────────────────────┤
│ 含义：{chunk['meaning']:<30}│
│ 场景：{chunk['scene']:<30}│
│ 原句：{chunk['sentence'][:36]:<36}│
│ 同义：{', '.join(chunk['synonyms']) if chunk['synonyms'] else '无':<30}│
│ 我的例句：{(chunk['my_sentence'] or '待补充')[:30]:<30}│
└─────────────────────────────────────────┘
""")


def interactive_add():
    """交互式添加语块"""
    collector = ChunkCollector()
    
    print("\n" + "=" * 50)
    print("添加新语块")
    print("=" * 50)
    
    phrase = input("语块：")
    sentence = input("原句：")
    meaning = input("含义：")
    scene = input("场景：")
    synonyms = input("同义（逗号分隔，可空）：")
    my_sentence = input("我的例句（可空）：")
    
    collector.add(
        phrase=phrase,
        sentence=sentence,
        meaning=meaning,
        scene=scene,
        synonyms=synonyms.split(',') if synonyms else [],
        my_sentence=my_sentence if my_sentence else None
    )


if __name__ == "__main__":
    collector = ChunkCollector()
    
    # 示例：添加一些语块
    if not collector.chunks:
        collector.add(
            phrase="take for granted",
            sentence="We often take our health for granted until we get sick.",
            meaning="认为...理所当然",
            scene="表达对某事的忽视",
            synonyms=["assume", "presume"],
            my_sentence="I took his help for granted, which was wrong."
        )
        collector.add(
            phrase="on the other hand",
            sentence="On the one hand, it's convenient. On the other hand, it's expensive.",
            meaning="另一方面",
            scene="对比观点",
            synonyms=["conversely", "in contrast"]
        )
    
    collector.list_all()
    print("\n")
    collector.review()
