import pandas as pd
from pathlib import Path


def 정제(df):
	df = df.copy()
	df["점수"] = pd.to_numeric(df["점수"], errors="coerce")

	df = df.dropna(subset=["점수"])
	print(f"점수 결측 제거 후: {len(df)}행")

	df = df.drop_duplicates()
	print(f"중복 행 제거 후: {len(df)}행")

	df["반"] = df["반"].astype("string").str.strip()
	df["과목"] = df["과목"].astype("string").str.strip()
	print(f"반·과목 공백 제거 후: {len(df)}행")

	valid_score = df["점수"].between(0, 100) & (df["점수"] % 1 == 0)
	df = df[valid_score].copy()
	df["점수"] = df["점수"].astype(int)
	print(f"유효하지 않은 점수 제거 후: {len(df)}행")

	return df


if __name__ == "__main__":
	csv_path = Path("scores_2026.csv")
	if not csv_path.is_file():
		csv_path = Path(__file__).resolve().parent / "scores_2026.csv"
	if not csv_path.is_file():
		raise FileNotFoundError(
			f"scores_2026.csv 파일을 찾을 수 없습니다. 실행 위치 또는 이 스크립트 폴더에 파일을 두세요: {csv_path}"
		)
	df = pd.read_csv(csv_path)
	required_columns = {"점수", "반", "과목"}
	missing_columns = required_columns - set(df.columns)
	if missing_columns:
		raise ValueError(f"CSV에 필요한 열이 없습니다: {', '.join(sorted(missing_columns))}")
	df = 정제(df)
	반별_점수_평균 = df.groupby("반")["점수"].mean()
	print("반별 점수 평균:")
	print(반별_점수_평균)

	과목_반별_점수_평균 = df.groupby(["과목", "반"])["점수"].mean()
	print("과목·반별 점수 평균:")
	print(과목_반별_점수_평균)

	df = df[df["과목"] == "수학"]
	print(f"수학 행 수: {len(df)}")
	print(df.head(5))

	반별_요약 = df.groupby("반")["점수"].agg(["count", "mean", "median", "max"]).round(2)
	print("반별 점수 개수·평균·중앙값·최댓값:")
	print(반별_요약)