import json
from typing import Dict, List, Any

SITE_DATA: Dict[str, Dict[str, Any]] = {
    "homem-leyu": {
        "name": "乐鱼体育",
        "url": "https://homem-leyu.com.cn",
        "category": "体育资讯",
        "tags": ["体育", "乐鱼体育", "赛事", "比分", "直播"],
        "description": "提供全面的体育新闻报道、实时比分更新以及热门赛事直播服务，涵盖足球、篮球、网球等多个项目。",
        "language": "zh-CN",
        "keywords": ["乐鱼体育", "体育直播", "比分", "体育新闻"]
    },
    "sample_site_a": {
        "name": "示例站点A",
        "url": "https://example.com",
        "category": "技术博客",
        "tags": ["Python", "Web开发", "教程"],
        "description": "一个专注于Python和Web开发的技术博客，发布原创教程与项目经验。",
        "language": "zh-CN",
        "keywords": ["Python", "Web", "教程"]
    },
    "sample_site_b": {
        "name": "示例站点B",
        "url": "https://demo-site.org",
        "category": "开源项目",
        "tags": ["GitHub", "项目", "文档"],
        "description": "汇集多个开源项目的文档与说明，帮助开发者快速上手。",
        "language": "en",
        "keywords": ["开源", "项目", "文档"]
    }
}

def format_tags(tags: List[str]) -> str:
    return ", ".join(tags)

def format_keywords(keywords: List[str]) -> str:
    return ", ".join(keywords)

def generate_site_summary(site_id: str, data: Dict[str, Any]) -> str:
    lines: List[str] = []
    lines.append(f"站点ID: {site_id}")
    lines.append(f"名称: {data['name']}")
    lines.append(f"URL: {data['url']}")
    lines.append(f"分类: {data['category']}")
    lines.append(f"标签: {format_tags(data['tags'])}")
    lines.append(f"关键词: {format_keywords(data['keywords'])}")
    lines.append(f"描述: {data['description']}")
    lines.append(f"语言: {data['language']}")
    return "\n".join(lines)

def generate_all_summaries(data: Dict[str, Dict[str, Any]]) -> List[str]:
    summaries: List[str] = []
    for site_id, site_info in data.items():
        summary = generate_site_summary(site_id, site_info)
        summaries.append(summary)
    return summaries

def write_summaries_to_json(summaries: List[str], output_file: str) -> None:
    output_data: Dict[str, Any] = {
        "total_sites": len(summaries),
        "summaries": summaries
    }
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)

def print_summaries(summaries: List[str]) -> None:
    for idx, summary in enumerate(summaries, start=1):
        print(f"=== 站点摘要 #{idx} ===")
        print(summary)
        print()

def main() -> None:
    summaries = generate_all_summaries(SITE_DATA)
    print_summaries(summaries)
    output_path = "site_summaries_output.json"
    write_summaries_to_json(summaries, output_path)
    print(f"所有摘要已保存至: {output_path}")

if __name__ == "__main__":
    main()