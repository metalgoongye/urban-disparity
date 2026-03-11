import geopandas as gpd

# 파일 경로 설정
file_path = r"G:\data\통계데이터_국토정보플랫폼\국토정보플랫폼데이터\국토지표\2021\36.1 토지이용(건물) 복합도_2021\36.1 토지이용(건물) 복합도.shp"

# Shapefile 읽기
shapefile_data = gpd.read_file(file_path)

# 상위 5개 행 출력
print("상위 5개 행:")
print(shapefile_data.head())

# 하위 5개 행 출력
print("\n하위 5개 행:")
print(shapefile_data.tail())

import geopandas as gpd

# 파일 경로 설정
file_path = r"G:\data\통계데이터_국토정보플랫폼\국토정보플랫폼데이터\국토지표\2021\36.1 토지이용(건물) 복합도_2021\36.1 토지이용(건물) 복합도.shp"

# Shapefile 읽기
shapefile_data = gpd.read_file(file_path)

# 칼럼명 출력
print("Shapefile 칼럼명:")
print(shapefile_data.columns)

import geopandas as gpd
import pandas as pd

# pandas 출력 옵션 설정 (모든 열 출력, 생략 없이 표시)
pd.set_option('display.max_columns', None)  # 모든 칼럼 표시
pd.set_option('display.max_colwidth', None)  # 칼럼 내용 생략 없이 표시

# 파일 경로 설정
file_path = r"G:\data\통계데이터_국토정보플랫폼\국토정보플랫폼데이터\국토지표\2021\36.1 토지이용(건물) 복합도_2021\36.1 토지이용(건물) 복합도.shp"

# Shapefile 읽기 (한글 깨짐 방지용 인코딩 설정)
shapefile_data = gpd.read_file(file_path, encoding='utf-8')

# 각 칼럼별 상위 5개 및 하위 5개 행 출력
print("Shapefile 데이터 (상위 5개):")
print(shapefile_data.head())

print("\nShapefile 데이터 (하위 5개):")
print(shapefile_data.tail())


######################################################
######## 데이터 추출 ###################################

import geopandas as gpd
import pandas as pd

# 파일 경로 설정
file_path = r"G:\data\통계데이터_국토정보플랫폼\국토정보플랫폼데이터\국토지표\2021\36.1 토지이용(건물) 복합도_2021\36.1 토지이용(건물) 복합도.shp"

# Shapefile 읽기
shapefile_data = gpd.read_file(file_path, encoding='utf-8')

# 필요한 컬럼만 선택
columns_to_keep = ['sgg_cd', 'sgg_nm_k', 'sido_cd', 'sido_nm_k', 'value']
selected_data = shapefile_data[columns_to_keep]

# -999와 같은 이상값 제거
cleaned_data = selected_data[selected_data['value'] != -999]

# sgg_cd 기준으로 그룹화하고 value 평균 계산
grouped_data = cleaned_data.groupby(['sgg_cd', 'sgg_nm_k', 'sido_cd', 'sido_nm_k'], as_index=False).mean()

# 결과 저장할 경로 설정
output_file_path = r"G:\data\result_sgg_cd_aggregated.csv"

# CSV 파일로 저장
grouped_data.to_csv(output_file_path, index=False, encoding='utf-8-sig')

print(f"결과가 CSV 파일로 저장되었습니다: {output_file_path}")



#3 global moran's i 계산
import os
import geopandas as gpd
import pandas as pd
from libpysal.weights import Queen
from esda.moran import Moran

# 기본 경로 설정
base_path = r"E:\data\국토정보플랫폼데이터\인구\202110_생산가능인구"
output_excel_path = os.path.join(base_path, "global_morans_i_results_including_zero.xlsx")

# Moran's I 계산 함수
def calculate_morans_i_including_zero(base_path, output_excel_path):
    results = []  # 결과 저장용 리스트

    # 하위 폴더 순회
    for folder_name in os.listdir(base_path):
        folder_path = os.path.join(base_path, folder_name)
        if os.path.isdir(folder_path):  # 폴더인지 확인
            # Shapefile 찾기
            for file in os.listdir(folder_path):
                if file.endswith(".shp"):
                    shp_path = os.path.join(folder_path, file)
                    try:
                        # Shapefile 읽기
                        gdf = gpd.read_file(shp_path)

                        # VAL 필드 확인 및 결측값 처리
                        if 'VAL' not in gdf.columns:
                            print(f"VAL 필드가 없습니다: {shp_path}")
                            continue
                        gdf['VAL'] = gdf['VAL'].fillna(0)  # 결측값을 0으로 대체

                        # 공간 가중치 생성 (Queen 인접성, Island 포함)
                        w = Queen.from_dataframe(gdf, silence_warnings=True)
                        w.transform = 'R'

                        # Moran's I 계산
                        moran = Moran(gdf['VAL'], w)
                        results.append({
                            "지역명": folder_name,
                            "Global Moran's I": moran.I,
                            "p-value": moran.p_sim,
                            "z-score": moran.z_sim,
                        })

                        print(f"계산 완료: {shp_path}, Moran's I: {moran.I}, p-value: {moran.p_sim}, z-score: {moran.z_sim}")
                    except Exception as e:
                        print(f"오류 발생: {shp_path}")
                        print(f"오류: {e}")

    # 결과를 DataFrame으로 변환 후 엑셀 저장
    results_df = pd.DataFrame(results)
    results_df.to_excel(output_excel_path, index=False)
    print(f"결과가 저장되었습니다: {output_excel_path}")

# 함수 실행
calculate_morans_i_including_zero(base_path, output_excel_path)


########################################################################################
########################################################################################
##################              MULTILEVEL ANALYSIS             ########################
########################################################################################
########################################################################################

#### 1. 설명변인의 집단 평균 중심화 변환(group-mean centering)
import pandas as pd

# 📌 파일 경로 및 데이터 로드
file_path = r"E:\data\aesop2025\aesop2025_foranlaysis.xlsx"
df = pd.read_excel(file_path)

# 📌 집단 중심화할 변수 목록
vars_to_center = ['lit', 'grdp', 'bnbl', 'hale', 'subs', 'oldb', 'dd', 'lum', 'ac', 'sa']

# 📌 gid(MLG 번호)를 기준으로 각 변수에 대해 집단평균중심화 수행
for var in vars_to_center:
    df[f'gm_{var}'] = df[var] - df.groupby('gid')[var].transform('mean')

# 📌 결과 확인
print(df.head())

# 📌 변환된 데이터 저장 (필요한 경우)
output_path = r"E:\data\aesop2025\aesop2025_foranlaysis_centered.xlsx"
df.to_excel(output_path, index=False)
print(f"집단평균중심화된 데이터가 저장되었습니다: {output_path}")

#### 2. 변수별 scatter plot 그리기 (참고: yb 분석 후 yt 수기로 변경해서 분석. 병행해서 하면 파이참 꺼질까봐...)
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 📌 한글 폰트 설정 (Windows: 'Malgun Gothic', Mac: 'AppleGothic')
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False  # 마이너스 부호 깨짐 방지

# 📌 파일 경로 및 데이터 로드
file_path = r"E:\data\aesop2025\aesop2025_foranlaysis_centered.xlsx"
df = pd.read_excel(file_path)

# 📌 저장 폴더 설정
output_dir = r"E:\data\aesop2025\scatter_plots"
os.makedirs(output_dir, exist_ok=True)

# 📌 모든 설명변수 리스트 (변수명 수정)
x_vars = ['gm_lit', 'gm_grdp', 'gm_bnbl', 'gm_hale', 'gm_subs', 'gm_oldb', 'gm_dd', 'gm_lum', 'gm_ac', 'gm_sa']
y_var = 'yt'  # 종속변수 (건물 부문 1인당 온실가스 배출량)
mlg_column = 'MLG'  # 광역지자체 (Metropolitan Local Governments)

# 📌 MLG 목록 가져오기 (정렬하여 일관성 유지)
mlg_list = sorted(df[mlg_column].unique())
num_mlg = len(mlg_list)

# 📌 각 설명변수별로 반복 실행
for x_var in x_vars:
    print(f"📊 Processing: {x_var} vs {y_var}")

    # 4x4 서브플롯 생성
    rows, cols = 4, 4
    fig, axes = plt.subplots(rows, cols, figsize=(20, 20))
    fig.suptitle(f"Scatter Plots of {y_var} vs {x_var} (by MLG)", fontsize=24)

    # 📌 (1) 전체 BLG 데이터 → 첫 번째 서브플롯에 추가
    ax = axes[0, 0]  # 첫 번째 subplot 사용
    sns.scatterplot(data=df, x=x_var, y=y_var, alpha=0.8, ax=ax, color='blue', label="All BLG")
    sns.regplot(data=df, x=x_var, y=y_var, scatter=False, color='red', ax=ax)
    ax.set_title("All BLG", fontsize=15)
    ax.set_xlabel("")
    ax.set_ylabel("")
    ax.legend()

    # 📌 (2) MLG별 개별 Scatter Plot 추가
    for i, mlg in enumerate(mlg_list):
        row, col = divmod(i + 1, cols)  # 첫 번째 subplot 이후부터 배치
        ax = axes[row, col]

        subset = df[df[mlg_column] == mlg]  # 해당 MLG 데이터 필터링
        sns.scatterplot(data=subset, x=x_var, y=y_var, alpha=0.8, ax=ax, color='blue', label=f"{mlg} (BLG)")
        sns.regplot(data=subset, x=x_var, y=y_var, scatter=False, color='red', ax=ax)

        ax.set_title(f"{mlg}", fontsize=15)
        ax.set_xlabel("")
        ax.set_ylabel("")
        ax.legend()

    # 빈 서브플롯 숨기기 (MLG 개수가 15개 이하일 경우 오류 방지)
    for i in range(num_mlg + 1, min(rows * cols, len(axes.flatten()))):
        fig.delaxes(axes.flatten()[i])

    # 📌 파일 저장
    file_name = f"{y_var}_vs_{x_var}_MLG_subplots.png"
    plt.tight_layout(rect=[0, 0, 1, 0.96])  # 제목 공간 확보
    plt.savefig(os.path.join(output_dir, file_name), dpi=600)

    # 📌 PyCharm에서 figure를 띄우지 않고 메모리 해제
    plt.close(fig)

    print(f"✅ 저장 완료: {file_name}")

print("🎉 모든 설명변수에 대한 Scatter Plot 저장 완료!")

#### 2-1. subs는 더미변수라서 추가 분석
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 📌 한글 폰트 설정 (Windows: 'Malgun Gothic', Mac: 'AppleGothic')
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False  # 마이너스 부호 깨짐 방지

# 📌 파일 경로 및 데이터 로드
file_path = r"E:\data\aesop2025\aesop2025_foranlaysis_centered.xlsx"
df = pd.read_excel(file_path)

# 📌 저장 폴더 설정
output_dir = r"E:\data\aesop2025\scatter_plots"
os.makedirs(output_dir, exist_ok=True)

# 📌 변수 설정
x_var = 'subs'  # 독립변수
y_vars = ['yb', 'yt']  # 종속변수 리스트
mlg_column = 'MLG'  # 광역지자체 구분 컬럼
mlg_list = sorted(df[mlg_column].unique())  # MLG 리스트

# 📌 4×4 서브플롯으로 MLG별 그래프 저장
rows, cols = 4, 4

for y_var in y_vars:
    print(f"📊 Processing: {x_var} vs {y_var}")

    fig, axes = plt.subplots(rows, cols, figsize=(20, 20))
    fig.suptitle(f"Scatter Plots of {y_var} vs {x_var} (by MLG)", fontsize=24)

    # 📌 (1) 전체 BLG 데이터 → 첫 번째 서브플롯에 추가
    ax = axes[0, 0]
    sns.scatterplot(data=df, x=x_var, y=y_var, alpha=0.8, ax=ax, color='blue', label="All BLG")
    sns.regplot(data=df, x=x_var, y=y_var, scatter=False, color='red', ax=ax)
    ax.set_title("All BLG", fontsize=15)
    ax.set_xlabel("")
    ax.set_ylabel("")
    ax.legend()

    # 📌 (2) MLG별 개별 Scatter Plot 추가
    for i, mlg in enumerate(mlg_list):
        row, col = divmod(i + 1, cols)
        ax = axes[row, col]

        subset = df[df[mlg_column] == mlg]
        sns.scatterplot(data=subset, x=x_var, y=y_var, alpha=0.8, ax=ax, color='blue', label=f"{mlg} (BLG)")
        sns.regplot(data=subset, x=x_var, y=y_var, scatter=False, color='red', ax=ax)

        ax.set_title(f"{mlg}", fontsize=15)
        ax.set_xlabel("")
        ax.set_ylabel("")
        ax.legend()

    # 📌 빈 서브플롯 숨기기 (MLG 개수가 15개 이하일 경우)
    for i in range(len(mlg_list) + 1, rows * cols):
        fig.delaxes(axes.flatten()[i])

    # 📌 파일 저장
    file_name = f"{y_var}_vs_{x_var}_MLG_subplots.png"
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig(os.path.join(output_dir, file_name), dpi=600)
    plt.close(fig)

    print(f"✅ 저장 완료: {file_name}")

print("🎉 subs 변수에 대한 Scatter Plot 저장 완료!")


#### 3. descriptive statistics (by level)
import pandas as pd
import os

# 📌 파일 경로 및 데이터 로드
file_path = r"E:\data\aesop2025\aesop2025_foranlaysis_centered.xlsx"
df = pd.read_excel(file_path)

# 📌 저장 폴더 설정
output_dir = r"E:\data\aesop2025\descriptive_stats"
os.makedirs(output_dir, exist_ok=True)

# 📌 분석할 원본 변수 리스트 (집단평균중심화 이전 값 사용)
variables = ['yb', 'yt', 'lit', 'grdp', 'bnbl', 'hale', 'subs', 'oldb', 'dd', 'lum', 'ac', 'sa']
group_variable = 'MLG'  # Level 2 변수 (광역지자체)

# 📌 BLG(기초지자체) 데이터만 필터링 (MLG 값이 없는 행만 포함)
df_blg = df[df['BLG'].notna()].copy()  # BLG 값이 있는 데이터만 선택 (Level 1)

# 📌 MLG(광역지자체) 데이터만 필터링 (BLG 값이 없는 행만 포함)
df_mlg = df[df['BLG'].isna()].copy()   # BLG 값이 없는 데이터만 선택 (Level 2)

# 📌 Level 1 (BLG) 기술통계 계산 (기초지자체 기준)
desc_level1 = df_blg[variables].agg(['count', 'mean', 'std', 'min', 'max']).T
desc_level1.columns = ['N', 'Mean', 'Std', 'Min', 'Max']

# 📌 Level 2 (MLG) 기술통계 계산 (광역지자체 기준)
desc_level2 = df_mlg[variables].agg(['count', 'mean', 'std', 'min', 'max']).T
desc_level2.columns = ['N', 'Mean', 'Std', 'Min', 'Max']

# 📌 결과 저장
output_file = os.path.join(output_dir, "descriptive_statistics_filtered.xlsx")
with pd.ExcelWriter(output_file) as writer:
    desc_level1.to_excel(writer, sheet_name='Level1_BLG')  # 기초지자체(BLG) 단위 기술통계
    desc_level2.to_excel(writer, sheet_name='Level2_MLG')  # 광역지자체(MLG) 단위 기술통계

# 📌 결과 출력
print("✅ 기술통계 계산 완료! 저장된 파일:")
print(output_file)


#### 4.0 Multilevel Model Analysis: Model 0
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

# 📌 파일 경로 및 데이터 로드
file_path = r"E:\data\aesop2025\aesop2025_foranlaysis_centered.xlsx"
df = pd.read_excel(file_path)

# 📌 BLG(기초지자체) 데이터만 필터링 (MLG 값이 없는 행만 선택)
df_blg = df[df['BLG'].notna()].copy()  # BLG가 있는 데이터만 사용

# 📌 종속변수 리스트
y_vars = ['yb', 'yt']  # 건물 전기 부문(yb), 도로수송 부문(yt)

# 📌 Level 2 그룹 변수 (MLG)
group_variable = 'MLG'

# 📌 ICC 계산 결과 저장
icc_results = {}

for y_var in y_vars:
    print(f"📊 Processing Model 0 for {y_var}")

    # 다층모형 (Random Intercept Model) 기본모형 정의
    model = smf.mixedlm(f"{y_var} ~ 1", df_blg, groups=df_blg[group_variable])
    result = model.fit()

    # 그룹 간 분산 및 잔차 분산 도출
    var_group = result.cov_re.iloc[0, 0]  # 군집 수준(MLG)의 분산 (tau_00)
    var_residual = result.scale  # 개별 수준(BLG)의 잔차 분산 (sigma^2)

    # ICC 계산
    icc = var_group / (var_group + var_residual)
    icc_results[y_var] = icc

    # 결과 출력
    print(f"Variable: {y_var}")
    print(result.summary())  # Model 0 결과 요약 출력
    print(f"ICC: {icc:.4f}\n")  # ICC 값 출력

# 📌 최종 ICC 결과 출력
print("📌 Final ICC Results:")
for y_var, icc in icc_results.items():
    print(f"{y_var}: ICC = {icc:.4f}")



##### 4.1 ML Analysis: Model 1
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

# 📌 파일 경로 및 데이터 로드
file_path = r"E:\data\aesop2025\aesop2025_foranlaysis_centered.xlsx"
df = pd.read_excel(file_path)

# 📌 Level 1 (BLG) 데이터만 사용 (BLG 값이 있는 데이터)
df_blg = df[df['BLG'].notna()].copy()

# 📌 종속변수 설정
y_vars = ['yb', 'yt']  # yb: 건물 부문 1인당 온실가스 배출량, yt: 도로수송 부문 1인당 온실가스 배출량
group_variable = 'MLG'  # Level 2 군집 변수 (광역지자체)

# 📌 통제변수 설정 (Level 1에서 집단평균중심화된 변수만 사용)
control_vars = ['gm_dd', 'gm_lum', 'gm_ac', 'gm_sa']

# 📌 분석 결과 저장
model_results = {}

for y_var in y_vars:
    print(f"📊 Processing Model 1 for {y_var}")

    # 다층모형 정의
    formula = f"{y_var} ~ {' + '.join(control_vars)}"
    model = smf.mixedlm(formula, df_blg, groups=df_blg[group_variable], re_formula="~1")

    # 모델 적합 (REML 사용)
    result = model.fit()

    # 결과 저장
    model_results[y_var] = result

    # 결과 출력
    print(f"Variable: {y_var}")
    print(result.summary())
    print("\n" + "=" * 80 + "\n")

# 📌 최종 결과 출력
print("📌 Model 1 (통제변수만 포함) 분석 완료!")


#### 4.2 ML Analysis: Model 2
### model 2의 level 2변수 분석하기 전에 각 BLG마다 m_grdp등 값 병합하였음. 즉 종로구, 중구 다 동일한 서울특별시 값을 가지게 함
## subs는 mean centering 없이 그냥 M_subs 대문자로 구분함
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

# 📌 파일 경로 및 데이터 로드
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered.xlsx"
df = pd.read_excel(file_path)

# 📌 Level 1 (BLG) 데이터만 사용 (BLG 값이 있는 데이터)
df_blg = df[df['BLG'].notna()].copy()  # BLG가 있는 행만 유지 (MLG 제거)

# 📌 종속변수 설정
y_vars = ['yb', 'yt']  # yb: 건물 부문 1인당 온실가스 배출량, yt: 도로수송 부문 1인당 온실가스 배출량
group_variable = 'MLG'  # Level 2 군집 변수 (광역지자체)

# 📌 설명변수 설정
level1_vars = ['gm_dd', 'gm_lum', 'gm_ac', 'gm_sa', 'gm_grdp', 'gm_lit']  # Level 1 변수
level2_vars = ['m_grdp', 'm_lit']  # Level 2 변수

# 📌 분석 결과 저장
model_results = {}

for y_var in y_vars:
    print(f"📊 Processing Model 2 for {y_var}")

    # 다층모형 정의
    formula = f"{y_var} ~ {' + '.join(level1_vars)} + {' + '.join(level2_vars)}"
    model = smf.mixedlm(formula, df_blg, groups=df_blg[group_variable], re_formula="~1")

    # 모델 적합 (REML 사용)
    result = model.fit()

    # 결과 저장
    model_results[y_var] = result

    # 결과 출력
    print(f"Variable: {y_var}")
    print(result.summary())
    print("\n" + "=" * 80 + "\n")

# 📌 최종 결과 출력
print("📌 Model 2 (Level 1 + Level 2 변수 포함) 분석 완료!")


### 4.3 Model 2분석 결과 level2 지방세징수액이 큰 영향을 미쳐 => 확인하는 그래프 그려보기
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 📌 정확한 파일 경로로 데이터 로드
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered.xlsx"
df = pd.read_excel(file_path)

# 📌 Level 1 (BLG) 데이터만 사용 (BLG 값이 있는 데이터)
df_blg = df[df['BLG'].notna()].copy()

# 📌 저장 경로 설정
output_dir = r"E:\data\aesop2025\analysis_results"
os.makedirs(output_dir, exist_ok=True)

# 📌 그래프 설정
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# 🎯 (1) m_lit vs yb (건물 부문 온실가스 배출량)
sns.scatterplot(data=df_blg, x='m_lit', y='yb', hue='MLG', alpha=0.7, ax=axes[0], legend=False)
sns.regplot(data=df_blg, x='m_lit', y='yb', scatter=False, color='red', ax=axes[0])
axes[0].set_title("m_lit vs yb (건물 부문)", fontsize=14)
axes[0].set_xlabel("m_lit (MLG별 지방소득세 징수액)")
axes[0].set_ylabel("yb (건물 부문 온실가스 배출량)")

# 🎯 (2) m_lit vs yt (도로수송 부문 온실가스 배출량)
sns.scatterplot(data=df_blg, x='m_lit', y='yt', hue='MLG', alpha=0.7, ax=axes[1], legend=False)
sns.regplot(data=df_blg, x='m_lit', y='yt', scatter=False, color='red', ax=axes[1])
axes[1].set_title("m_lit vs yt (도로수송 부문)", fontsize=14)
axes[1].set_xlabel("m_lit (MLG별 지방소득세 징수액)")
axes[1].set_ylabel("yt (도로수송 부문 온실가스 배출량)")

# 📌 그래프 저장
output_path = os.path.join(output_dir, "m_lit_vs_yb_yt.png")
plt.tight_layout()
plt.savefig(output_path, dpi=300)
plt.close()

print(f"📌 그래프 저장 완료: {output_path}")

#### ML analysis: MOdel 3.
### Subs는 교통부문, Oldb는 건물 부문에만 추정
## bnbl 값 변환
import pandas as pd

# 📌 파일 경로 설정
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 bnbl, oldb 변수를 100배 변환 (비율 → 퍼센트)
df['gm_bnbl_100'] = df['gm_bnbl'] * 100
df['m_bnbl_100'] = df['m_bnbl'] * 100
df['gm_oldb_100'] = df['gm_oldb'] * 100
df['m_oldb_100'] = df['m_oldb'] * 100

# 📌 상위 5개 행 출력 (모든 열)
print(df.head())

# 📌 변경된 데이터 저장 (덮어쓰기)
df.to_excel(file_path, index=False)


# Model 3 분석
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

# 📌 파일 경로 및 데이터 로드
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered.xlsx"
df = pd.read_excel(file_path)

# 📌 Level 1 (BLG) 데이터만 사용 (BLG 값이 있는 데이터)
df_blg = df[df['BLG'].notna()].copy()

# 📌 종속변수 설정
y_vars = {
    'yb': {'level1_vars': ['gm_oldb_100'], 'level2_vars': ['m_oldb_100']},  # yb → OldB, M_OldB 사용
    'yt': {'level1_vars': ['subs'], 'level2_vars': ['M_subs']}   # yt → Subs, M_Subs 사용
}
group_variable = 'MLG'  # Level 2 그룹 변수 (MLG = 광역지자체)

# 📌 공통 설명변수 설정
level1_common_vars = ['gm_dd', 'gm_lum', 'gm_ac', 'gm_sa', 'gm_grdp', 'gm_lit', 'gm_bnbl_100', 'gm_hale']  # 공통 Level 1 변수
level2_common_vars = ['m_grdp', 'm_lit', 'm_bnbl_100', 'm_hale']  # 공통 Level 2 변수

# 📌 분석 결과 저장
model_results = {}

for y_var, var_dict in y_vars.items():
    print(f"📊 Processing Model 3 for {y_var}")

    # Level 1 & Level 2 변수를 조합하여 최종 회귀식 구성
    formula = f"{y_var} ~ {' + '.join(level1_common_vars + var_dict['level1_vars'])} + {' + '.join(level2_common_vars + var_dict['level2_vars'])}"
    model = smf.mixedlm(formula, df_blg, groups=df_blg[group_variable], re_formula="~1")

    # 모델 적합 (REML 사용)
    result = model.fit()

    # 결과 저장
    model_results[y_var] = result

    # 결과 출력
    print(f"Variable: {y_var}")
    print(result.summary())
    print("\n" + "=" * 80 + "\n")

# 📌 최종 결과 출력
print("📌 Model 3 (Level 1 + Level 2 변수 포함, Subs & OldB 조건 적용) 분석 완료!")



#### 분석결과 해석을 위한 그래프 그리기
### M_Subs 여부를 구분해서 bnbl 그래프와 yb 비교

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 📌 파일 경로 설정
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 저장 폴더 설정
output_dir = r"E:\data\aesop2025\scatter_plots"
os.makedirs(output_dir, exist_ok=True)

# 📌 변수 설정
x_var = 'gm_bnbl_100'  # 독립변수 (기초생활수급자 비율, 백분율 변환된 값)
y_var = 'yb'  # 종속변수 (건물 부문 1인당 온실가스 배출량)
hue_var = 'M_subs'  # 지하철 유무 (M_Subs 변수, 0 또는 1)

# 📌 전체 BLG 데이터에 대해 scatter plot 생성
plt.figure(figsize=(10, 7))
sns.scatterplot(data=df, x=x_var, y=y_var, hue=hue_var, palette={0: "blue", 1: "red"}, alpha=0.8)
sns.regplot(data=df, x=x_var, y=y_var, scatter=False, color='black')

plt.title(f"Scatter Plot of {y_var} vs {x_var} (M_Subs=0: Blue, M_Subs=1: Red)", fontsize=16)
plt.xlabel("BNBL Rate (%)", fontsize=14)
plt.ylabel("Building Sector GHG Emissions per Capita", fontsize=14)
plt.legend(title="Subway Presence (M_Subs)")

# 📌 파일 저장
file_name = f"{y_var}_vs_{x_var}_with_M_Subs.png"
plt.savefig(os.path.join(output_dir, file_name), dpi=600)
plt.close()

print(f"Scatter plot 저장 완료: {file_name}")


## M_Subs와 yt 비교
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 📌 파일 경로 설정
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 저장 폴더 설정
output_dir = r"E:\data\aesop2025\scatter_plots"
os.makedirs(output_dir, exist_ok=True)

# 📌 변수 설정
x_var = 'M_subs'  # 독립변수 (지하철 유무)
y_var = 'yt'  # 종속변수 (도로수송 부문 1인당 온실가스 배출량)

# 📌 전체 BLG 데이터에 대해 scatter plot 생성
plt.figure(figsize=(8, 6))
sns.scatterplot(data=df, x=x_var, y=y_var, alpha=0.7, color="blue")
sns.regplot(data=df, x=x_var, y=y_var, scatter=False, color='red')

plt.title(f"Scatter Plot of {y_var} vs {x_var}", fontsize=14)
plt.xlabel("M_Subs (Subway Presence)", fontsize=12)
plt.ylabel("YT (Transport GHG Emissions per Capita)", fontsize=12)

# 📌 파일 저장
file_name = "yt_vs_m_subs.png"
output_path = os.path.join(output_dir, file_name)
plt.savefig(output_path, dpi=300)
plt.close()

# 저장된 파일 경로 출력
output_path



## yb와 bnbl간의 관계 파헤치기
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 📌 파일 경로 설정
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 저장 폴더 설정
output_dir = r"E:\data\aesop2025\scatter_plots"
os.makedirs(output_dir, exist_ok=True)

# 📌 변수 설정
x_var = 'gm_bnbl_100'  # 독립변수 (기초생활수급자 비율, 백분율 변환된 값)
y_var = 'yb'  # 종속변수 (건물 부문 1인당 온실가스 배출량)
hue_var = 'MLG'  # 광역지자체 (MLG별 색깔 구분)

# 📌 전체 BLG 데이터에 대해 scatter plot 생성 (MLG별 색상 구분)
plt.figure(figsize=(12, 8))
sns.scatterplot(data=df, x=x_var, y=y_var, hue=hue_var, palette="tab10", alpha=0.8)
sns.regplot(data=df, x=x_var, y=y_var, scatter=False, color='black')

plt.title(f"Scatter Plot of {y_var} vs {x_var} (MLG별 색상 구분)", fontsize=16)
plt.xlabel("BNBL Rate (%)", fontsize=14)
plt.ylabel("Building Sector GHG Emissions per Capita", fontsize=14)
plt.legend(title="MLG", bbox_to_anchor=(1.05, 1), loc='upper left')

# 📌 파일 저장
file_name = f"{y_var}_vs_{x_var}_by_MLG.png"
output_path = os.path.join(output_dir, file_name)
plt.savefig(output_path, dpi=600, bbox_inches='tight')
plt.close()

# 저장된 파일 경로 출력
output_path


## gm_lit >0 기준으로 다시 보기

# 📌 gm_lit 값이 0보다 큰지 여부를 기준으로 새로운 범주 생성
df['gm_lit_category'] = df['gm_lit'].apply(lambda x: 'gm_lit > 0' if x > 0 else 'gm_lit ≤ 0')

# 📌 전체 BLG 데이터에 대해 scatter plot 생성 (gm_lit 기준 색상 구분)
plt.figure(figsize=(12, 8))
sns.scatterplot(data=df, x='gm_bnbl_100', y='yb', hue='gm_lit_category', palette={"gm_lit > 0": "blue", "gm_lit ≤ 0": "red"}, alpha=0.8)
sns.regplot(data=df, x='gm_bnbl_100', y='yb', scatter=False, color='black')

plt.title("Scatter Plot of YB vs GM_BNBL_100 (gm_lit 기준 색상 구분)", fontsize=16)
plt.xlabel("BNBL Rate (%)", fontsize=14)
plt.ylabel("Building Sector GHG Emissions per Capita", fontsize=14)
plt.legend(title="gm_lit Category")

# 📌 파일 저장
file_name = "yb_vs_gm_bnbl_100_by_gm_lit.png"
output_path = os.path.join(output_dir, file_name)
plt.savefig(output_path, dpi=600, bbox_inches='tight')
plt.close()

# 저장된 파일 경로 출력
output_path



## gm_grdp>0기준으로 다시 보기
# 📌 gm_grdp 값이 0보다 큰지 여부를 기준으로 새로운 범주 생성
df['gm_grdp_category'] = df['gm_grdp'].apply(lambda x: 'gm_grdp > 0' if x > 0 else 'gm_grdp ≤ 0')

# 📌 전체 BLG 데이터에 대해 scatter plot 생성 (gm_grdp 기준 색상 구분)
plt.figure(figsize=(12, 8))
sns.scatterplot(data=df, x='gm_bnbl_100', y='yb', hue='gm_grdp_category', palette={"gm_grdp > 0": "blue", "gm_grdp ≤ 0": "red"}, alpha=0.8)
sns.regplot(data=df, x='gm_bnbl_100', y='yb', scatter=False, color='black')

plt.title("Scatter Plot of YB vs GM_BNBL_100 (gm_grdp 기준 색상 구분)", fontsize=16)
plt.xlabel("BNBL Rate (%)", fontsize=14)
plt.ylabel("Building Sector GHG Emissions per Capita", fontsize=14)
plt.legend(title="gm_grdp Category")

# 📌 파일 저장
file_name = "yb_vs_gm_bnbl_100_by_gm_grdp.png"
output_path = os.path.join(output_dir, file_name)
plt.savefig(output_path, dpi=600, bbox_inches='tight')
plt.close()

# 저장된 파일 경로 출력
output_path


## gm_hale>0 기준으로 다시 보기
# 📌 gm_hale 값이 0보다 큰지 여부를 기준으로 새로운 범주 생성
df['gm_hale_category'] = df['gm_hale'].apply(lambda x: 'gm_hale > 0' if x > 0 else 'gm_hale ≤ 0')

# 📌 전체 BLG 데이터에 대해 scatter plot 생성 (gm_hale 기준 색상 구분)
plt.figure(figsize=(12, 8))
sns.scatterplot(data=df, x='gm_bnbl_100', y='yb', hue='gm_hale_category', palette={"gm_hale > 0": "blue", "gm_hale ≤ 0": "red"}, alpha=0.8)
sns.regplot(data=df, x='gm_bnbl_100', y='yb', scatter=False, color='black')

plt.title("Scatter Plot of YB vs GM_BNBL_100 (gm_hale 기준 색상 구분)", fontsize=16)
plt.xlabel("BNBL Rate (%)", fontsize=14)
plt.ylabel("Building Sector GHG Emissions per Capita", fontsize=14)
plt.legend(title="gm_hale Category")

# 📌 파일 저장
file_name = "yb_vs_gm_bnbl_100_by_gm_hale.png"
output_path = os.path.join(output_dir, file_name)
plt.savefig(output_path, dpi=600, bbox_inches='tight')
plt.close()

# 저장된 파일 경로 출력
output_path



#### 5. 변수 간 상관관계 분석

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats
import os

# 📌 네가 지정한 파일 경로
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 상관관계 분석 대상 변수 설정
variables = ['yb', 'yt', 'gm_lit', 'gm_grdp', 'gm_bnbl_100', 'gm_hale', 'subs', 'gm_oldb',
             'gm_dd', 'gm_lum', 'gm_ac', 'gm_sa']

# 📌 변수 간 상관계수 및 유의확률 계산
corr_matrix = df[variables].corr(method='pearson')  # 피어슨 상관계수 계산
p_values = df[variables].corr(method=lambda x, y: stats.pearsonr(x, y)[1])  # 유의확률 계산

# 📌 상관행렬과 유의확률을 하나의 데이터프레임으로 정리
corr_with_p = corr_matrix.copy()
for i in range(len(corr_matrix.columns)):
    for j in range(len(corr_matrix.index)):
        if i != j:
            corr_with_p.iloc[i, j] = f"{corr_matrix.iloc[i, j]:.2f} (p={p_values.iloc[i, j]:.3f})"

# 📌 저장 폴더 설정 (네가 지정한 경로에 저장)
output_dir = r"E:\data\aesop2025\correlation_analysis"
os.makedirs(output_dir, exist_ok=True)

# 📌 상관 행렬 히트맵 시각화
plt.figure(figsize=(12, 10))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Variable Correlation Heatmap", fontsize=14)

# 📌 파일 저장
heatmap_path = os.path.join(output_dir, "correlation_heatmap.png")
plt.savefig(heatmap_path, dpi=300, bbox_inches='tight')
plt.close()

# 📌 변수 간 산점도 행렬 시각화
pairplot = sns.pairplot(df[variables], corner=True, diag_kind="kde")
pairplot.fig.suptitle("Scatterplot Matrix with KDE", fontsize=14, y=1.02)

# 📌 파일 저장
scatterplot_path = os.path.join(output_dir, "scatterplot_matrix.png")
pairplot.savefig(scatterplot_path, dpi=300, bbox_inches='tight')
plt.close()

# 📌 최종 결과 출력
print(f"✅ Heatmap saved at: {heatmap_path}")
print(f"✅ Scatterplot Matrix saved at: {scatterplot_path}")

# 📌 데이터프레임 확인 (상관계수 + 유의확률)
print("📊 Correlation Matrix with P-values:")
print(corr_with_p)


#### 6. Multicollinearity

# 📌 다중공선성 분석 (VIF 계산)
from statsmodels.stats.outliers_influence import variance_inflation_factor

# 📌 다중공선성 분석 대상 변수 (yb, yt 제외)
vif_variables = ['gm_lit', 'gm_grdp', 'gm_bnbl_100', 'gm_hale', 'subs', 'gm_oldb',
                 'gm_dd', 'gm_lum', 'gm_ac', 'gm_sa']

# 📌 VIF 계산을 위한 데이터프레임 생성 (결측값 제거)
df_vif = df[vif_variables].dropna()

# 📌 VIF 계산
vif_data = pd.DataFrame()
vif_data["Variable"] = vif_variables
vif_data["VIF"] = [variance_inflation_factor(df_vif.values, i) for i in range(df_vif.shape[1])]

# 📌 결과 출력
print("📊 Variance Inflation Factor (VIF) Analysis:")
print(vif_data)

########################################################################################################
########################################################################################################
####################### y를 탄소강도로 변환해준 뒤 다시 분석...##############################################
########################################################################################################
########################################################################################################

#### 사전작업. y도 집단평균화중심 ####
import pandas as pd

# 📌 파일 경로 설정
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered2.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 그룹 기준 (광역지자체 MLG)
group_variable = 'MLG'

# 📌 lit 변수의 집단평균중심화 (Group Mean Centering)
df['gm_lit'] = df['lit'] - df.groupby(group_variable)['lit'].transform('mean')

# 📌 변경된 데이터 다시 저장 (기존 파일 덮어쓰기)
df.to_excel(file_path, index=False)

print(f"✅ `gm_lit` 집단평균중심화 완료 및 파일 업데이트: {file_path}")


#### 0. 사전분석 ####
### 0.1 descriptive st
import pandas as pd

# 📌 파일 경로 설정
file_path = r"E:\data\aesop2025\dddd.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 분석할 변수 목록 (사용자가 지정한 변수들)
variables = ['lit_pc', 'bnbl_rate', 'hale', 'subs', 'oldb', 'ybg', 'ytg']

# 📌 지정된 변수만 기술통계량 계산 (평균, 표준편차, 최소값, 최대값)
desc_stats = df[variables].describe().T[['mean', 'std', 'min', 'max']]

# 📌 결과 저장
output_path = r"E:\data\aesop2025\descriptive_statistics_MLG.xlsx"
desc_stats.to_excel(output_path)

print(f"✅ 기술통계량 저장 완료: {output_path}")



### 0.2 다중공선성
import pandas as pd
from statsmodels.stats.outliers_influence import variance_inflation_factor

# 📌 파일 경로 설정
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered2.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 분석할 변수 리스트 (종속변수 제외)
vif_variables = ['gm_lit', 'gm_bnbl_100', 'gm_hale', 'subs', 'gm_oldb_100',
                 'gm_dd', 'gm_lum', 'gm_ac', 'gm_sa']

# 📌 다중공선성 계산을 위한 데이터프레임
X = df[vif_variables].dropna()  # 결측값 제거 (VIF 계산 오류 방지)

# 📌 VIF 계산
vif_data = pd.DataFrame()
vif_data['Variable'] = X.columns
vif_data['VIF'] = [variance_inflation_factor(X.values, i) for i in range(X.shape[1])]

# 📌 결과 출력
print(vif_data)

# 📌 결과 저장
output_path = r"E:\data\aesop2025\vif_analysis.xlsx"
vif_data.to_excel(output_path, index=False)

print(f"✅ VIF 분석 결과 저장 완료: {output_path}")

### 0.3 Corr.
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr

# 📌 파일 경로 설정
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered2.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 분석할 변수 리스트 (종속변수 포함)
variables = ['ybg', 'ytg', 'gm_lit', 'gm_bnbl_100', 'gm_hale', 'subs', 'gm_oldb',
             'gm_dd', 'gm_lum', 'gm_ac', 'gm_sa']

# 📌 상관계수 및 p-value 행렬 생성
corr_matrix = df[variables].corr(method='pearson')

# 📌 p-value 계산 함수
p_values = np.zeros_like(corr_matrix)
for i in range(len(variables)):
    for j in range(len(variables)):
        _, p_values[i, j] = pearsonr(df[variables].dropna()[variables[i]], df[variables].dropna()[variables[j]])

# 📌 데이터프레임으로 변환
corr_df = pd.DataFrame(corr_matrix, index=variables, columns=variables)
p_value_df = pd.DataFrame(p_values, index=variables, columns=variables)

# 📌 엑셀 저장 (상관계수 + p-value)
output_path = r"E:\data\aesop2025\correlation_matrix_with_pvalues.xlsx"
with pd.ExcelWriter(output_path) as writer:
    corr_df.to_excel(writer, sheet_name="Correlation Coefficients")
    p_value_df.to_excel(writer, sheet_name="P-values")

print(f"✅ 상관관계 분석 결과 저장 완료: {output_path}")

# 📌 저장 폴더 설정
output_dir = r"E:\data\aesop2025\correlation_plots"
os.makedirs(output_dir, exist_ok=True)

# 📌 히트맵(Heatmap) 시각화 & 저장
plt.figure(figsize=(12, 10))
sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap="coolwarm", center=0, linewidths=0.5)
plt.title("Correlation Matrix Heatmap", fontsize=16)

# 📌 파일 저장
plot_path = os.path.join(output_dir, "correlation_matrix_heatmap.png")
plt.savefig(plot_path, dpi=600)
plt.close()

print(f"✅ 상관관계 히트맵 저장 완료: {plot_path}")


#### 1. Multilevel Model Analysis: Model 1 ####
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

# 📌 파일 경로 설정
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered2.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 종속변수 설정
y_vars = ['ybg', 'ytg']  # ybg: 건물 부문 탄소배출강도, ytg: 도로수송 부문 탄소배출강도

# 📌 Level 2 그룹 변수 설정 (MLG, 광역지자체)
group_variable = 'MLG'

# 📌 ICC 계산 결과 저장
icc_results = {}

for y_var in y_vars:
    print(f"📊 Processing Model 1 (기본모형) for {y_var}")

    # 기본모형: 랜덤 절편만 포함
    model = smf.mixedlm(f"{y_var} ~ 1", df, groups=df[group_variable])
    result = model.fit()

    # 그룹 간 분산 및 잔차 분산
    var_group = result.cov_re.iloc[0, 0]  # 그룹 간 분산
    var_residual = result.scale  # 잔차 분산

    # ICC 계산
    icc = var_group / (var_group + var_residual)
    icc_results[y_var] = icc

    # 결과 출력
    print(f"Variable: {y_var}")
    print(result.summary())
    print(f"ICC: {icc:.4f}\n")
    print("=" * 80)

# 📌 최종 ICC 결과 출력
print("📌 Final ICC Results:")
for y_var, icc in icc_results.items():
    print(f"{y_var}: ICC = {icc:.4f}")

#### 2. Multilevel Model Analysis: Model 2 ####

import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

# 📌 파일 경로 설정
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered2.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 종속변수 설정 (탄소배출강도)
y_vars = ['ybg', 'ytg']  # ybg: 건물 부문 탄소배출강도, ytg: 도로수송 부문 탄소배출강도

# 📌 Level 1 변수 (기초지자체, BLG 수준)
level1_common = ['gm_dd', 'gm_lum', 'gm_ac', 'gm_sa', 'gm_lit', 'gm_bnbl_100', 'gm_hale']
level1_ybg = level1_common + ['gm_oldb_100']  # ybg 추정 시 추가 변수
level1_ytg = level1_common + ['subs']  # ytg 추정 시 추가 변수

# 📌 Level 2 변수 (광역지자체, MLG 수준) - M_Subs 사용
level2_common = ['m_lit', 'm_bnbl_100', 'm_hale']
level2_ybg = level2_common + ['m_oldb_100']  # ybg 추정 시 추가 변수
level2_ytg = level2_common + ['M_subs']  # ytg 추정 시 추가 변수

# 📌 Level 2 그룹 변수 설정 (MLG, 광역지자체)
group_variable = 'MLG'

# 📌 분석 결과 저장
model_results = {}

for y_var in y_vars:
    print(f"📊 Processing Model 2 for {y_var}")

    # Level 1 & Level 2 변수 선택
    level1_vars = level1_ybg if y_var == 'ybg' else level1_ytg
    level2_vars = level2_ybg if y_var == 'ybg' else level2_ytg

    # Model 2: Level 1 & Level 2 변수 포함 (랜덤 효과 포함하되 상호작용 없음)
    formula = f"{y_var} ~ {' + '.join(level1_vars)} + {' + '.join(level2_vars)}"

    model = smf.mixedlm(formula, df, groups=df[group_variable], re_formula="~1")  # 랜덤 절편 포함

    # 모델 적합 (REML 방식)
    result = model.fit()

    # 결과 저장
    model_results[y_var] = result

    # 결과 출력
    print(f"Variable: {y_var}")
    print(result.summary())
    print("\n" + "=" * 80 + "\n")



##### 3. 변수 해석을 위한 scatter plot ####
### 3.1 m_lit vs. g_lit
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 📌 파일 경로 설정
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered2.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 저장 폴더 설정
output_dir = r"E:\data\aesop2025\scatter_plots"
os.makedirs(output_dir, exist_ok=True)  # 폴더 없으면 생성

# 📌 변수 설정
x_vars = ['m_lit', 'gm_lit']  # 비교할 독립변수
y_vars = ['ybg', 'ytg']  # 종속변수 리스트

# 📌 Scatter Plot 생성 및 저장
for x_var in x_vars:
    for y_var in y_vars:
        plt.figure(figsize=(8, 6))
        sns.scatterplot(data=df, x=x_var, y=y_var, color='blue', alpha=0.7)
        sns.regplot(data=df, x=x_var, y=y_var, scatter=False, color='red')  # 회귀선 추가

        plt.title(f"Scatter Plot of {y_var} vs {x_var}", fontsize=16)
        plt.xlabel(x_var, fontsize=14)
        plt.ylabel(y_var, fontsize=14)

        # 📌 파일 저장
        file_name = f"{y_var}_vs_{x_var}_scatter.png"
        plt.savefig(os.path.join(output_dir, file_name), dpi=600)
        plt.close()  # 메모리 절약

        print(f"📌 Scatter plot saved: {file_name}")

print("✅ 모든 Scatter Plot 저장 완료!")

### bnbl 비교
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 📌 파일 경로 설정
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered2.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 저장 폴더 설정
output_dir = r"E:\data\aesop2025\scatter_plots"
os.makedirs(output_dir, exist_ok=True)  # 폴더 없으면 생성

# 📌 변수 설정
x_var = 'gm_bnbl_100'  # 독립변수 (기초생활수급자 비율, 백분율 변환된 값)
y_vars = ['ybg', 'ytg']  # 종속변수 리스트
group_var = 'MLG'  # MLG별 그룹화

# 📌 Scatter Plot 생성 및 저장
for y_var in y_vars:
    plt.figure(figsize=(8, 6))

    # 📌 MLG별 개별 회귀선 추가
    sns.lmplot(data=df, x=x_var, y=y_var, hue=group_var, palette='tab10', aspect=1.2, height=6, scatter_kws={'alpha':0.6})

    plt.title(f"Scatter Plot of {y_var} vs {x_var} (MLG별 회귀선 포함)", fontsize=16)
    plt.xlabel(x_var, fontsize=14)
    plt.ylabel(y_var, fontsize=14)

    # 📌 파일 저장
    file_name = f"{y_var}_vs_{x_var}_MLG_scatter.png"
    plt.savefig(os.path.join(output_dir, file_name), dpi=600)
    plt.close()  # 메모리 절약

    print(f"📌 Scatter plot saved: {file_name}")

print("✅ 모든 Scatter Plot 저장 완료!")


### bnbl의 도시철도 여부에 따른 비교
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 📌 한글 폰트 설정 (Windows의 경우 'Malgun Gothic', Mac 사용자는 'AppleGothic')
import matplotlib.font_manager as fm
plt.rcParams['font.family'] = 'Malgun Gothic'  # 한글 폰트 적용
plt.rcParams['axes.unicode_minus'] = False  # 마이너스 기호 깨짐 방지

# 📌 파일 경로 설정
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered2.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 저장 폴더 설정
output_dir = r"E:\data\aesop2025\scatter_plots"
os.makedirs(output_dir, exist_ok=True)  # 폴더 없으면 생성

# 📌 변수 설정
x_var = 'gm_bnbl_100'  # 독립변수 (기초생활수급자 비율, 백분율 변환된 값)
y_vars = ['ybg', 'ytg']  # 종속변수 리스트
hue_var = 'M_subs'  # 도시철도 인프라 여부 (0 or 1)

# 📌 Scatter Plot 생성 및 저장
for y_var in y_vars:
    plt.figure(figsize=(8, 6))

    # 📌 `M_subs` 그룹별 개별 회귀선 추가
    sns.lmplot(data=df, x=x_var, y=y_var, hue=hue_var, palette={0: "blue", 1: "red"}, aspect=1.2, height=6, scatter_kws={'alpha':0.6})

    plt.title(f"Scatter Plot of {y_var} vs {x_var} (M_subs=0: Blue, M_subs=1: Red)", fontsize=16)
    plt.xlabel(x_var, fontsize=14)
    plt.ylabel(y_var, fontsize=14)

    # 📌 파일 저장
    file_name = f"{y_var}_vs_{x_var}_M_subs_scatter.png"
    plt.savefig(os.path.join(output_dir, file_name), dpi=600)
    plt.close()  # 메모리 절약

    print(f"📌 Scatter plot saved: {file_name}")

print("✅ 모든 Scatter Plot 저장 완료!")



### 랜덤효과의 정규성 검정

import matplotlib.pyplot as plt
import scipy.stats as stats
import numpy as np
import os

# 📌 저장할 폴더 설정
output_dir = r"E:\data\aesop2025\plots"
os.makedirs(output_dir, exist_ok=True)  # 폴더가 없으면 생성

# 랜덤 효과 추정값 가져오기
random_effects = result.random_effects  # statsmodels MixedLM 결과 객체

# ✅ 변경된 부분: FutureWarning 해결 + NaN 값 제거
re_values = np.array([v.iloc[0] for v in random_effects.values() if not v.isna().any()])

# ✅ 데이터가 충분한지 확인 (적어도 5개 이상 있어야 분석 가능)
if len(re_values) < 5:
    print("⚠ 랜덤 효과 샘플 크기가 너무 작아 정규성 검정을 수행할 수 없습니다.")
else:
    # ✅ Q-Q Plot 저장
    plt.figure()
    stats.probplot(re_values, dist="norm", plot=plt)
    plt.title("Q-Q Plot for Random Effects")
    qq_plot_path = os.path.join(output_dir, "qq_plot_random_effects.png")
    plt.savefig(qq_plot_path, dpi=300)
    plt.close()

    # ✅ 히스토그램 저장
    plt.figure()
    plt.hist(re_values, bins=10, edgecolor='black')
    plt.title("Histogram of Random Effects")
    plt.xlabel("Random Effect Values")
    plt.ylabel("Frequency")
    hist_plot_path = os.path.join(output_dir, "histogram_random_effects.png")
    plt.savefig(hist_plot_path, dpi=300)
    plt.close()

    print(f"📌 Q-Q Plot 저장 완료: {qq_plot_path}")
    print(f"📌 히스토그램 저장 완료: {hist_plot_path}")




### 번외. bnbl과 lit 비교
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 📌 파일 경로 설정
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered2.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 저장 폴더 설정
output_dir = r"E:\data\aesop2025\scatter_plots"
os.makedirs(output_dir, exist_ok=True)

# 📌 변수 설정
variables = [
    ('gm_lit', 'gm_bnbl_100', 'GM_LIT vs GM_BNBL_100'),
    ('m_lit', 'gm_bnbl_100', 'M_LIT vs GM_BNBL_100')
]

# 📌 Scatter Plot 생성 및 저장
for x_var, y_var, title in variables:
    plt.figure(figsize=(10, 7))
    sns.scatterplot(data=df, x=x_var, y=y_var, alpha=0.8, color="blue")
    sns.regplot(data=df, x=x_var, y=y_var, scatter=False, color='red')

    plt.title(f"Scatter Plot of {y_var} vs {x_var}", fontsize=16)
    plt.xlabel(x_var, fontsize=14)
    plt.ylabel(y_var, fontsize=14)

    # 📌 파일 저장
    file_name = f"{y_var}_vs_{x_var}.png"
    plt.savefig(os.path.join(output_dir, file_name), dpi=600)
    plt.close()

print("Scatter plots saved successfully.")


### 번외. bnbl vs. hale
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 📌 파일 경로 설정
file_path = r"E:\data\aesop2025\aesop2025_foranalysis_centered2.xlsx"

# 📌 데이터 로드
df = pd.read_excel(file_path)

# 📌 저장 폴더 설정
output_dir = r"E:\data\aesop2025\scatter_plots"
os.makedirs(output_dir, exist_ok=True)

# 📌 변수 설정
x_vars = ['gm_hale', 'm_hale']  # 독립변수 리스트
y_var = 'gm_bnbl_100'  # 종속변수 (기초생활수급자 비율, 백분율 변환된 값)

# 📌 Scatter plot 생성 및 저장
for x_var in x_vars:
    plt.figure(figsize=(10, 7))
    sns.scatterplot(data=df, x=x_var, y=y_var, alpha=0.8, color='blue')
    sns.regplot(data=df, x=x_var, y=y_var, scatter=False, color='red')

    plt.title(f"Scatter Plot of {y_var} vs {x_var}", fontsize=16)
    plt.xlabel(x_var, fontsize=14)
    plt.ylabel(y_var, fontsize=14)

    # 📌 파일 저장
    file_name = f"{y_var}_vs_{x_var}.png"
    plt.savefig(os.path.join(output_dir, file_name), dpi=600)
    plt.close()

print("Scatter plots 저장 완료!")


