import os
import os.path as osp
import numpy as np
import json
import tigre
from tigre.algorithms import fdk
from tigre.utilities.geometry import Geometry
import yaml
import matplotlib.pyplot as plt
import openpyxl

def get_geometry_tigre(cfg):
    if cfg["mode"] == "parallel":
        geo = tigre.geometry(mode="parallel", nVoxel=np.array(cfg["nVoxel"][::-1]))
    elif cfg["mode"] == "cone":
        geo = tigre.geometry(mode="cone")
    else:
        raise NotImplementedError("Unsupported scanner mode!")
    
    geo.DSD = cfg["DSD"]
    geo.DSO = cfg["DSO"]
    geo.nDetector = np.array(cfg["nDetector"])
    geo.sDetector = np.array(cfg["sDetector"])
    geo.dDetector = geo.sDetector / geo.nDetector
    geo.nVoxel = np.array(cfg["nVoxel"][::-1])
    geo.sVoxel = np.array(cfg["sVoxel"][::-1])
    geo.dVoxel = geo.sVoxel / geo.nVoxel
    geo.offOrigin = np.array(cfg["offOrigin"][::-1])
    geo.offDetector = np.array([cfg["offDetector"][1], cfg["offDetector"][0], 0])
    # geo.accuracy = cfg["accuracy"]
    geo.accuracy = 1
    geo.filter = cfg["filter"]
    return geo

def reconstruct_fdk_two_views(drr_path, cfg_path, normmode="xray"):

    with open(cfg_path, "r") as handle:
        scanner_cfg = yaml.safe_load(handle)

    # cfg = scanner_cfg["scanner"]
    geo = get_geometry_tigre(scanner_cfg)
    print("tqf", geo.accuracy)
    # angles & projections
#135 #215
    angles = np.array([np.deg2rad(125) , np.deg2rad(55)])
    # angles = np.array([np.deg2rad(215+270)])
    projections = []
    drr_lists = sorted(os.listdir(drr_path))

    for drr_p in drr_lists:
        proj_path = osp.join(drr_path, drr_p)
        proj = np.load(proj_path)
        if normmode == "xray":
            # print(normmode, np.max(proj), np.min(proj))
            pass

        elif normmode == "drr":
            proj = (proj.astype("float32") - np.min(proj))/(np.max(proj) - np.min(proj))
            # print(normmode, np.max(proj), np.min(proj))
        # proj *= 50
        # proj -= 25
        # print(np.max(proj), np.min(proj))
        # proj *= 20
        # proj -= 15
        
        #뒤집어서 넣어야함
        proj = np.rot90(proj, k=2)
        
        projections.append(proj)
        
    projections = np.stack(projections, axis=0)

    # FDK 재구성
    # print(f"[Case {case_id:03d}] FDK from 2-view DRR 시작...")
    recon = fdk(projections, geo, angles)
    # print(np.max(recon), np.min(recon))
    # print(f"[Case {case_id:03d}] 완료.")

    # 결과 시각화
    # plt.imshow(recon[geo.nVoxel[0] // 2], cmap='gray')
    # plt.title(f"FDK (2-views: 135°, 215°)")
    # plt.axis('off')
    # plt.show()

    return recon

def reconstruct_fdk_one_view_angle1(drr_path, cfg_path, normmode="xray"):

    with open(cfg_path, "r") as handle:
        scanner_cfg = yaml.safe_load(handle)

    # cfg = scanner_cfg["scanner"]
    geo = get_geometry_tigre(scanner_cfg)
    print("tqf", geo.accuracy)
    # angles & projections
#135 #215
    angles = np.array([np.deg2rad(125)])
    # angles = np.array([np.deg2rad(215+270)])
    projections = []
    drr_lists = sorted(os.listdir(drr_path))

    for i, drr_p in enumerate(drr_lists):
        if i == 1:
            continue
        proj_path = osp.join(drr_path, drr_p)
        proj = np.load(proj_path)
        if normmode == "xray":
            # print(normmode, np.max(proj), np.min(proj))
            pass

        elif normmode == "drr":
            proj = (proj.astype("float32") - np.min(proj))/(np.max(proj) - np.min(proj))
            # print(normmode, np.max(proj), np.min(proj))
        # proj *= 50
        # proj -= 25
        # print(np.max(proj), np.min(proj))
        # proj *= 20
        # proj -= 15
        
        #뒤집어서 넣어야함
        proj = np.rot90(proj, k=2)
        
        projections.append(proj)
        
    projections = np.stack(projections, axis=0)

    # FDK 재구성
    # print(f"[Case {case_id:03d}] FDK from 2-view DRR 시작...")
    recon = fdk(projections, geo, angles)
    # print(np.max(recon), np.min(recon))
    # print(f"[Case {case_id:03d}] 완료.")

    # 결과 시각화
    # plt.imshow(recon[geo.nVoxel[0] // 2], cmap='gray')
    # plt.title(f"FDK (2-views: 135°, 215°)")
    # plt.axis('off')
    # plt.show()

    return recon

def reconstruct_fdk_one_view_angle2(drr_path, cfg_path, normmode="xray"):

    with open(cfg_path, "r") as handle:
        scanner_cfg = yaml.safe_load(handle)

    # cfg = scanner_cfg["scanner"]
    geo = get_geometry_tigre(scanner_cfg)
    print("tqf", geo.accuracy)
    # angles & projections
#135 #215
    angles = np.array([np.deg2rad(55)])
    # angles = np.array([np.deg2rad(215+270)])
    projections = []
    drr_lists = sorted(os.listdir(drr_path))

    for i, drr_p in enumerate(drr_lists):
        if i == 0:
            continue
        proj_path = osp.join(drr_path, drr_p)
        proj = np.load(proj_path)
        if normmode == "xray":
            # print(normmode, np.max(proj), np.min(proj))
            pass

        elif normmode == "drr":
            proj = (proj.astype("float32") - np.min(proj))/(np.max(proj) - np.min(proj))
            # print(normmode, np.max(proj), np.min(proj))
        # proj *= 50
        # proj -= 25
        # print(np.max(proj), np.min(proj))
        # proj *= 20
        # proj -= 15
        
        #뒤집어서 넣어야함
        proj = np.rot90(proj, k=2)
        
        projections.append(proj)
        
    projections = np.stack(projections, axis=0)

    # FDK 재구성
    # print(f"[Case {case_id:03d}] FDK from 2-view DRR 시작...")
    recon = fdk(projections, geo, angles)
    # print(np.max(recon), np.min(recon))
    # print(f"[Case {case_id:03d}] 완료.")

    # 결과 시각화
    # plt.imshow(recon[geo.nVoxel[0] // 2], cmap='gray')
    # plt.title(f"FDK (2-views: 135°, 215°)")
    # plt.axis('off')
    # plt.show()

    return recon
from scipy.ndimage import rotate
def extract_rotated_axial_slice(volume, angle_deg):
   
    rotated = rotate(volume, axes=(1, 2), angle=-55, reshape=False, order=1)
    plt.imshow(rotated[len(rotated) // 2], cmap='gray')
    plt.title(f"FDK (2-views: 135°, 215°)")
    plt.axis('off')
    plt.show()

    return rotated

# 예시: 135도 방향 단면 보기

import openpyxl
wb = openpyxl.load_workbook(r"X:\!project\!2025_pCTgeneration_2V_CBCT\data\!DRRTraining\except_list_by_registration_quality.xlsx")
ws = wb["Sheet1"]
# 확인

# 실행 예시
# wb = openpyxl.load_workbook()
n_basepath = r"X:\!project\!2025_pCTgeneration_2V_CBCT\data\!redo_data\npy_data_debug"
drr_basepath = r"X:\!project\!2025_pCTgeneration_2V_CBCT\data\!redo_data\fiducial_drr_extracted_all_patients"
cfg_basepath = r"X:\!project\!2025_pCTgeneration_2V_CBCT\data\yml_data_CT_paired"
n_dirs_list = sorted(os.listdir(r"X:\!project\!2025_pCTgeneration_2V_CBCT\data\!redo_data\npy_data_debug"))
drr_dirs_list = sorted(os.listdir(drr_basepath))
cfg_dirs_list = sorted(os.listdir(cfg_basepath))

drr_only_basepath = r"X:\!project\!2025_pCTgeneration_2V_CBCT\data\!redo_data\fiducial_drr_extracted_all_patients"
drr_only_dirs_list = sorted(os.listdir(drr_only_basepath))

# n_dirs_list = n_dirs_list[125:]
# cfg_dirs_list = cfg_dirs_list[125:]

import SimpleITK as sitk 
for idx, (drr_dir, drr_only_dir, cfg_dir_, n_dir_) in enumerate(zip(drr_dirs_list, drr_only_dirs_list, cfg_dirs_list, n_dirs_list)):
    mrn = drr_dir.split("_")[0]
    print(mrn)
    num = int(mrn[1:])
    if num >= 125:
        pass 
    else:
        continue
    cfg_dir = mrn + "_scanner.yml"
    n_dir = mrn + "_CT.nii.gz"
    n_nii = sitk.ReadImage(os.path.join(n_basepath, n_dir))
    # print(n_nii.GetSize())
    if ws.cell(idx + 1, 1).value is None:
        print(ws.cell(idx + 1, 1).value)
        # recon = reconstruct_fdk_two_views(os.path.join(drr_basepath, drr_dir), os.path.join(cfg_basepath, cfg_dir), normmode="drr")
        recon_1 = reconstruct_fdk_one_view_angle1(os.path.join(drr_basepath, drr_dir), os.path.join(cfg_basepath, cfg_dir), normmode="drr")
        recon_2 = reconstruct_fdk_one_view_angle2(os.path.join(drr_basepath, drr_dir), os.path.join(cfg_basepath, cfg_dir), normmode="drr")
        # recon = np.rot90(recon, k=2, axes=(0, 2))
        # recon = np.transpose(recon, (1, 2, 0))
        recon_1_itk = sitk.GetImageFromArray(recon_1)
        recon_1_itk.CopyInformation(n_nii)
        recon_2_itk = sitk.GetImageFromArray(recon_2)
        recon_2_itk.CopyInformation(n_nii)
        # sitk.WriteImage(recon_itk, os.path.join(r"X:\!project\!2025_pCTgeneration_2V_CBCT\data", "recon_itk.nii.gz"))
        np.save(os.path.join(r"X:\!project\!2025_pCTgeneration_2V_CBCT\data\!redo_data\fiducial_fdk_each", "%s_fdk_withXray_1.npy" %(mrn)), recon_1)
        np.save(os.path.join(r"X:\!project\!2025_pCTgeneration_2V_CBCT\data\!redo_data\fiducial_fdk_each", "%s_fdk_withXray_2.npy" %(mrn)), recon_2)
        sitk.WriteImage(recon_1_itk, os.path.join(os.path.join(r"X:\!project\!2025_pCTgeneration_2V_CBCT\data\!redo_data\fiducial_fdk_each_nii", "%s_fdk_onlyXray_1.nii.gz" %(mrn))))
        sitk.WriteImage(recon_2_itk, os.path.join(os.path.join(r"X:\!project\!2025_pCTgeneration_2V_CBCT\data\!redo_data\fiducial_fdk_each_nii", "%s_fdk_onlyXray_2.nii.gz" %(mrn))))

    else:
        recon_1 = reconstruct_fdk_one_view_angle1(os.path.join(drr_basepath, drr_dir), os.path.join(cfg_basepath, cfg_dir), normmode="drr")
        recon_2 = reconstruct_fdk_one_view_angle2(os.path.join(drr_basepath, drr_dir), os.path.join(cfg_basepath, cfg_dir), normmode="drr")
        # recon = np.rot90(recon, k=2, axes=(0, 2))
        # recon = np.transpose(recon, (1, 2, 0))
        recon_1_itk = sitk.GetImageFromArray(recon_1)
        recon_1_itk.CopyInformation(n_nii)
        recon_2_itk = sitk.GetImageFromArray(recon_2)
        recon_2_itk.CopyInformation(n_nii)
        # sitk.WriteImage(recon_itk, os.path.join(r"X:\!project\!2025_pCTgeneration_2V_CBCT\data", "recon_itk.nii.gz"))
        np.save(os.path.join(r"X:\!project\!2025_pCTgeneration_2V_CBCT\data\!redo_data\fiducial_fdk_each", "%s_fdk_withDRR_1.npy" %(mrn)), recon_1)
        np.save(os.path.join(r"X:\!project\!2025_pCTgeneration_2V_CBCT\data\!redo_data\fiducial_fdk_each", "%s_fdk_withDRR_2.npy" %(mrn)), recon_2)
        sitk.WriteImage(recon_1_itk, os.path.join(os.path.join(r"X:\!project\!2025_pCTgeneration_2V_CBCT\data\!redo_data\fiducial_fdk_each_nii", "%s_fdk_onlyDRR_1.nii.gz" %(mrn))))
        sitk.WriteImage(recon_2_itk, os.path.join(os.path.join(r"X:\!project\!2025_pCTgeneration_2V_CBCT\data\!redo_data\fiducial_fdk_each_nii", "%s_fdk_onlyDRR_2.nii.gz" %(mrn))))


    
