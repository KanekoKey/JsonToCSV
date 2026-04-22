# -*-coding:utf-8-*-
################################################
# 目的　　　　　：JsonファイルをCSVに変換する。
################################################

import json
import csv

# JSONファイルのロード
json_dict = json.load(open('output.json', 'r', encoding="utf_8_sig"))
# list of dictの抽出
target_dicts = json_dict['html_attributions']

with open('output.csv', 'w', encoding="utf_8_sig") as f:
    # dialectの登録
    csv.register_dialect('dialect01', doublequote=True, quoting=csv.QUOTE_ALL)
    # DictWriter作成
    writer = csv.DictWriter(f, fieldnames=target_dicts[0].keys(), dialect='dialect01')
    # CSVへの書き込み
    writer.writeheader()
    for target_dict in target_dicts:
        writer.writerow(target_dict)
