"""مولّد تلقائياً — مكتبة robotdatapy لـ APL.

مكتبة robotdatapy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية robotdatapy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROBOTDATAPY_FUNCS = {
    "روبوتداتابي_باج_ريدير_تكرار_راو_ميساجيس": "robotdatapy.bag_reader.iter_raw_messages",
    "روبوتداتابي_بيانات_اري_بيانات_اري_بيانات": "robotdatapy.data.array_data.ArrayData",
    "روبوتداتابي_بيانات_اري_بيانات_اري_بيانات_بيانات": "robotdatapy.data.array_data.ArrayData.data",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات": "robotdatapy.data.pose_data.PoseData",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_T_WB": "robotdatapy.data.pose_data.PoseData.T_WB",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_أي_ستاتيك_تف_فروم_باج": "robotdatapy.data.pose_data.PoseData.any_static_tf_from_bag",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_إلى_كسف": "robotdatapy.data.pose_data.PoseData.to_csv",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_إلى_يفو": "robotdatapy.data.pose_data.PoseData.to_evo",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_انسخ": "robotdatapy.data.pose_data.PoseData.copy",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_بلوت_2_د": "robotdatapy.data.pose_data.PoseData.plot2d",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_بلوت_3_د": "robotdatapy.data.pose_data.PoseData.plot3d",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_بلوت_وفير_وقت": "robotdatapy.data.pose_data.PoseData.plot_over_time",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_بوس": "robotdatapy.data.pose_data.PoseData.pose",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_بوسيتيون": "robotdatapy.data.pose_data.PoseData.position",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_ستاتيك_تف_فروم_باج": "robotdatapy.data.pose_data.PoseData.static_tf_from_bag",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_ستاتيك_تف_قاموس_فروم_باج": "robotdatapy.data.pose_data.PoseData.static_tf_dict_from_bag",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_فروم_TUM_تكست": "robotdatapy.data.pose_data.PoseData.from_TUM_txt",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_فروم_باج": "robotdatapy.data.pose_data.PoseData.from_bag",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_فروم_باج_تف": "robotdatapy.data.pose_data.PoseData.from_bag_tf",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_فروم_تيميس_اند_بوسيس": "robotdatapy.data.pose_data.PoseData.from_times_and_poses",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_فروم_قاموس": "robotdatapy.data.pose_data.PoseData.from_dict",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_فروم_كسف": "robotdatapy.data.pose_data.PoseData.from_csv",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_فروم_كمد_جت_كسف": "robotdatapy.data.pose_data.PoseData.from_kmd_gt_csv",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_فروم_كيتي": "robotdatapy.data.pose_data.PoseData.from_kitti",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_فروم_كيتي_راو": "robotdatapy.data.pose_data.PoseData.from_kitti_raw",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_فروم_يامل": "robotdatapy.data.pose_data.PoseData.from_yaml",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_كل_بوسيس": "robotdatapy.data.pose_data.PoseData.all_poses",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_كليب": "robotdatapy.data.pose_data.PoseData.clip",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_مسار_طول": "robotdatapy.data.pose_data.PoseData.path_length",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_مولتيبلي": "robotdatapy.data.pose_data.PoseData.multiply",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_ورينتاتيون": "robotdatapy.data.pose_data.PoseData.orientation",
    "روبوتداتابي_بيانات_بوس_بيانات_بوس_بيانات_ينف": "robotdatapy.data.pose_data.PoseData.inv",
    "روبوتداتابي_بيانات_بوس_بيانات_تف_توبيكس": "robotdatapy.data.pose_data.tf_topics",
    "روبوتداتابي_بيانات_بوينتكلاود_بيانات_بوينت_كلاود": "robotdatapy.data.pointcloud_data.PointCloud",
    "روبوتداتابي_بيانات_بوينتكلاود_بيانات_بوينت_كلاود_بيانات": "robotdatapy.data.pointcloud_data.PointCloudData",
    "روبوتداتابي_بيانات_بوينتكلاود_بيانات_بوينت_كلاود_بيانات_بوينتكلاود": "robotdatapy.data.pointcloud_data.PointCloudData.pointcloud",
    "روبوتداتابي_بيانات_بوينتكلاود_بيانات_بوينت_كلاود_بيانات_فروم_باج": "robotdatapy.data.pointcloud_data.PointCloudData.from_bag",
    "روبوتداتابي_بيانات_بوينتكلاود_بيانات_بوينت_كلاود_بيانات_فروم_باج_ليفوكس": "robotdatapy.data.pointcloud_data.PointCloudData.from_bag_livox",
    "روبوتداتابي_بيانات_بوينتكلاود_بيانات_بوينت_كلاود_بيانات_كليب": "robotdatapy.data.pointcloud_data.PointCloudData.clip",
    "روبوتداتابي_بيانات_بوينتكلاود_بيانات_بوينت_كلاود_بيانات_مسج_هيدير": "robotdatapy.data.pointcloud_data.PointCloudData.msg_header",
    "روبوتداتابي_بيانات_بوينتكلاود_بيانات_بوينت_كلاود_جلب_كسي": "robotdatapy.data.pointcloud_data.PointCloud.get_xy",
    "روبوتداتابي_بيانات_بوينتكلاود_بيانات_بوينت_كلاود_جلب_كسيز": "robotdatapy.data.pointcloud_data.PointCloud.get_xyz",
    "روبوتداتابي_بيانات_بوينتكلاود_بيانات_بوينت_كلاود_فروم_ليفوكس_مسج": "robotdatapy.data.pointcloud_data.PointCloud.from_livox_msg",
    "روبوتداتابي_بيانات_بوينتكلاود_بيانات_بوينت_كلاود_فروم_مسج": "robotdatapy.data.pointcloud_data.PointCloud.from_msg",
    "روبوتداتابي_بيانات_بوينتكلاود_بيانات_بوينت_كلاود_يكستراكت_فيلدس": "robotdatapy.data.pointcloud_data.PointCloud.extract_fields",
    "روبوتداتابي_بيانات_بوينتكلاود_بيانات_دتيب_فروم_فيلدس": "robotdatapy.data.pointcloud_data.dtype_from_fields",
    "روبوتداتابي_بيانات_جبس_بيانات_GPS_بيانات": "robotdatapy.data.gps_data.GPSData",
    "روبوتداتابي_بيانات_جبس_بيانات_GPS_بيانات_التيتود": "robotdatapy.data.gps_data.GPSData.altitude",
    "روبوتداتابي_بيانات_جبس_بيانات_GPS_بيانات_بلوت_2_د": "robotdatapy.data.gps_data.GPSData.plot2d",
    "روبوتداتابي_بيانات_جبس_بيانات_GPS_بيانات_رم_نانس": "robotdatapy.data.gps_data.GPSData.rm_nans",
    "روبوتداتابي_بيانات_جبس_بيانات_GPS_بيانات_فروم_باج": "robotdatapy.data.gps_data.GPSData.from_bag",
    "روبوتداتابي_بيانات_جبس_بيانات_GPS_بيانات_كوفاريانك": "robotdatapy.data.gps_data.GPSData.covariance",
    "روبوتداتابي_بيانات_جبس_بيانات_GPS_بيانات_لات_لون_الت": "robotdatapy.data.gps_data.GPSData.lat_lon_alt",
    "روبوتداتابي_بيانات_جبس_بيانات_GPS_بيانات_لاتيتود": "robotdatapy.data.gps_data.GPSData.latitude",
    "روبوتداتابي_بيانات_جبس_بيانات_GPS_بيانات_لونجيتود": "robotdatapy.data.gps_data.GPSData.longitude",
    "روبوتداتابي_بيانات_جبس_بيانات_GPS_بيانات_مسار_طول": "robotdatapy.data.gps_data.GPSData.path_length",
    "روبوتداتابي_بيانات_جبس_بيانات_GPS_بيانات_وتم": "robotdatapy.data.gps_data.GPSData.utm",
    "روبوتداتابي_بيانات_جينيرال_بيانات_جينيرال_بيانات": "robotdatapy.data.general_data.GeneralData",
    "روبوتداتابي_بيانات_جينيرال_بيانات_جينيرال_بيانات_بيانات": "robotdatapy.data.general_data.GeneralData.data",
    "روبوتداتابي_بيانات_جينيرال_بيانات_جينيرال_بيانات_فروم_باج": "robotdatapy.data.general_data.GeneralData.from_bag",
    "روبوتداتابي_بيانات_روبوت_بيانات_روبوت_بيانات": "robotdatapy.data.robot_data.RobotData",
    "روبوتداتابي_بيانات_روبوت_بيانات_روبوت_بيانات_باج_ت_مدى": "robotdatapy.data.robot_data.RobotData.bag_t_range",
    "روبوتداتابي_بيانات_روبوت_بيانات_روبوت_بيانات_توبيك_ت_0": "robotdatapy.data.robot_data.RobotData.topic_t0",
    "روبوتداتابي_بيانات_روبوت_بيانات_روبوت_بيانات_توبيك_ت_مدى": "robotdatapy.data.robot_data.RobotData.topic_t_range",
    "روبوتداتابي_بيانات_روبوت_بيانات_روبوت_بيانات_توبيك_تف": "robotdatapy.data.robot_data.RobotData.topic_tf",
    "روبوتداتابي_بيانات_روبوت_بيانات_روبوت_بيانات_جلب_ابسولوت_باج_وقت": "robotdatapy.data.robot_data.RobotData.get_absolute_bag_time",
    "روبوتداتابي_بيانات_روبوت_بيانات_روبوت_بيانات_جلب_فال": "robotdatapy.data.robot_data.RobotData.get_val",
    "روبوتداتابي_بيانات_روبوت_بيانات_روبوت_بيانات_ديسترو_إلى_تيبيستور": "robotdatapy.data.robot_data.RobotData.distro_to_typestore",
    "روبوتداتابي_بيانات_روبوت_بيانات_روبوت_بيانات_ضبط_ت_0": "robotdatapy.data.robot_data.RobotData.set_t0",
    "روبوتداتابي_بيانات_روبوت_بيانات_روبوت_بيانات_ضبط_تيميس": "robotdatapy.data.robot_data.RobotData.set_times",
    "روبوتداتابي_بيانات_روبوت_بيانات_روبوت_بيانات_كليب": "robotdatapy.data.robot_data.RobotData.clip",
    "روبوتداتابي_بيانات_روبوت_بيانات_روبوت_بيانات_نيريست_وقت": "robotdatapy.data.robot_data.RobotData.nearest_time",
    "روبوتداتابي_بيانات_روبوت_بيانات_روبوت_بيانات_يدكس": "robotdatapy.data.robot_data.RobotData.idx",
    "روبوتداتابي_بيانات_روبوت_بيانات_ميب_اعكس_مكرر": "robotdatapy.data.robot_data.maybe_reverse_iterator",
    "روبوتداتابي_بيانات_فوسيون_فوس_جبس_اند_لوكال_بوس_يستيماتيس": "robotdatapy.data_fusion.fuse_gps_and_local_pose_estimates",
    "روبوتداتابي_بيانات_فيل_بيانات_فيل_بيانات": "robotdatapy.data.vel_data.VelData",
    "روبوتداتابي_بيانات_فيل_بيانات_فيل_بيانات_انج_فيل": "robotdatapy.data.vel_data.VelData.ang_vel",
    "روبوتداتابي_بيانات_فيل_بيانات_فيل_بيانات_فروم_نومبي": "robotdatapy.data.vel_data.VelData.from_numpy",
    "روبوتداتابي_بيانات_فيل_بيانات_فيل_بيانات_لين_فيل": "robotdatapy.data.vel_data.VelData.lin_vel",
    "روبوتداتابي_بيانات_ودوم_بيانات_ودوم_بيانات": "robotdatapy.data.odom_data.OdomData",
    "روبوتداتابي_بيانات_ودوم_بيانات_ودوم_بيانات_انج_فيل": "robotdatapy.data.odom_data.OdomData.ang_vel",
    "روبوتداتابي_بيانات_ودوم_بيانات_ودوم_بيانات_بوس": "robotdatapy.data.odom_data.OdomData.pose",
    "روبوتداتابي_بيانات_ودوم_بيانات_ودوم_بيانات_بوسيتيون": "robotdatapy.data.odom_data.OdomData.position",
    "روبوتداتابي_بيانات_ودوم_بيانات_ودوم_بيانات_ضبط_T_بريمولتيبلي": "robotdatapy.data.odom_data.OdomData.set_T_premultiply",
    "روبوتداتابي_بيانات_ودوم_بيانات_ودوم_بيانات_ضبط_T_بوستمولتيبلي": "robotdatapy.data.odom_data.OdomData.set_T_postmultiply",
    "روبوتداتابي_بيانات_ودوم_بيانات_ودوم_بيانات_فروم_بوس_بيانات": "robotdatapy.data.odom_data.OdomData.from_pose_data",
    "روبوتداتابي_بيانات_ودوم_بيانات_ودوم_بيانات_فروم_نبي": "robotdatapy.data.odom_data.OdomData.from_npy",
    "روبوتداتابي_بيانات_ودوم_بيانات_ودوم_بيانات_فروم_نومبي": "robotdatapy.data.odom_data.OdomData.from_numpy",
    "روبوتداتابي_بيانات_ودوم_بيانات_ودوم_بيانات_لين_فيل": "robotdatapy.data.odom_data.OdomData.lin_vel",
    "روبوتداتابي_بيانات_ودوم_بيانات_ودوم_بيانات_ورينتاتيون": "robotdatapy.data.odom_data.OdomData.orientation",
    "روبوتداتابي_بيانات_يمج_بيانات_يمج_بيانات": "robotdatapy.data.img_data.ImgData",
    "روبوتداتابي_بيانات_يمج_بيانات_يمج_بيانات_إلى_اضمم": "robotdatapy.data.img_data.ImgData.to_zip",
    "روبوتداتابي_بيانات_يمج_بيانات_يمج_بيانات_إلى_مب_4": "robotdatapy.data.img_data.ImgData.to_mp4",
    "روبوتداتابي_بيانات_يمج_بيانات_يمج_بيانات_إلى_نبز": "robotdatapy.data.img_data.ImgData.to_npz",
    "روبوتداتابي_بيانات_يمج_بيانات_يمج_بيانات_شو": "robotdatapy.data.img_data.ImgData.show",
    "روبوتداتابي_بيانات_يمج_بيانات_يمج_بيانات_فروم_اضمم": "robotdatapy.data.img_data.ImgData.from_zip",
    "روبوتداتابي_بيانات_يمج_بيانات_يمج_بيانات_فروم_باج": "robotdatapy.data.img_data.ImgData.from_bag",
    "روبوتداتابي_بيانات_يمج_بيانات_يمج_بيانات_فروم_قاموس": "robotdatapy.data.img_data.ImgData.from_dict",
    "روبوتداتابي_بيانات_يمج_بيانات_يمج_بيانات_فروم_كيتي": "robotdatapy.data.img_data.ImgData.from_kitti",
    "روبوتداتابي_بيانات_يمج_بيانات_يمج_بيانات_فروم_نبز": "robotdatapy.data.img_data.ImgData.from_npz",
    "روبوتداتابي_بيانات_يمج_بيانات_يمج_بيانات_كليب": "robotdatapy.data.img_data.ImgData.clip",
    "روبوتداتابي_بيانات_يمج_بيانات_يمج_بيانات_يكستراكت_بارامس": "robotdatapy.data.img_data.ImgData.extract_params",
    "روبوتداتابي_بيانات_يمج_بيانات_يمج_بيانات_يمج": "robotdatapy.data.img_data.ImgData.img",
    "روبوتداتابي_بيانات_يمج_بيانات_يمج_بيانات_يمج_هيدير": "robotdatapy.data.img_data.ImgData.img_header",
    "روبوتداتابي_ترانسفورم_R_ت_إلى_ترانسفورم": "robotdatapy.transform.R_t_to_transform",
    "روبوتداتابي_ترانسفورم_T_2_د_2_T_3_د": "robotdatapy.transform.T2d_2_T3d",
    "روبوتداتابي_ترانسفورم_T_3_د_2_T_2_د": "robotdatapy.transform.T3d_2_T2d",
    "روبوتداتابي_ترانسفورم_T_ماج": "robotdatapy.transform.T_mag",
    "روبوتداتابي_ترانسفورم_ارونس": "robotdatapy.transform.aruns",
    "روبوتداتابي_ترانسفورم_ترانسفورم": "robotdatapy.transform.transform",
    "روبوتداتابي_ترانسفورم_ترانسفورم_إلى_جتسام": "robotdatapy.transform.transform_to_gtsam",
    "روبوتداتابي_ترانسفورم_ترانسفورم_إلى_كسيثيتا": "robotdatapy.transform.transform_to_xytheta",
    "روبوتداتابي_ترانسفورم_ترانسفورم_إلى_كسيز_ربي": "robotdatapy.transform.transform_to_xyz_rpy",
    "روبوتداتابي_ترانسفورم_ترانسفورم_إلى_كسيز_كوات": "robotdatapy.transform.transform_to_xyz_quat",
    "روبوتداتابي_ترانسفورم_ترانسفورم_إلى_كسيزربي": "robotdatapy.transform.transform_to_xyzrpy",
    "روبوتداتابي_ترانسفورم_ترانسفورم_فيك": "robotdatapy.transform.transform_vec",
    "روبوتداتابي_ترانسفورم_كسيثيتا_إلى_ترانسفورم": "robotdatapy.transform.xytheta_to_transform",
    "روبوتداتابي_ترانسفورم_كسيز_ربي_إلى_ترانسفورم": "robotdatapy.transform.xyz_rpy_to_transform",
    "روبوتداتابي_ترانسفورم_كسيز_كوات_إلى_ترانسفورم": "robotdatapy.transform.xyz_quat_to_transform",
    "روبوتداتابي_ترانسفورم_متوسط": "robotdatapy.transform.mean",
    "روبوتداتابي_ترانسفورم_ينتيربولات_ترانسفورمس": "robotdatapy.transform.interpolate_transforms",
    "روبوتداتابي_جيوميتري_سيركل": "robotdatapy.geometry.Circle",
    "روبوتداتابي_جيوميتري_سيركل_تقاطع": "robotdatapy.geometry.circle_intersection",
    "روبوتداتابي_روس_مسج_كونفيرت_بوس_مسج_2_بوسيتيون": "robotdatapy.ros_msg_convert.pose_msg_2_position",
    "روبوتداتابي_روس_مسج_كونفيرت_بوس_مسج_2_ترانسفورم": "robotdatapy.ros_msg_convert.pose_msg_2_transform",
    "روبوتداتابي_روس_مسج_كونفيرت_بوس_مسج_2_كوات": "robotdatapy.ros_msg_convert.pose_msg_2_quat",
    "روبوتداتابي_روس_مسج_كونفيرت_ستامب_2_عشري": "robotdatapy.ros_msg_convert.stamp_2_float",
    "روبوتداتابي_روس_مسج_كونفيرت_ستامب_2_نانوسيك": "robotdatapy.ros_msg_convert.stamp_2_nanosec",
    "روبوتداتابي_كاميرا_بيكسيل_ديبث_2_كسيز": "robotdatapy.camera.pixel_depth_2_xyz",
    "روبوتداتابي_كاميرا_كاميرا_بارامس": "robotdatapy.camera.CameraParams",
    "روبوتداتابي_كاميرا_كاميرا_بارامس_فروم_باج": "robotdatapy.camera.CameraParams.from_bag",
    "روبوتداتابي_كاميرا_كاميرا_بارامس_فروم_مسج": "robotdatapy.camera.CameraParams.from_msg",
    "روبوتداتابي_كاميرا_كسيز_2_بيكسيل": "robotdatapy.camera.xyz_2_pixel",
    "روبوتداتابي_كلي_بلوت_تراجيكتوري_بلوت_تراجيكتوري_بارامس": "robotdatapy.cli.plot_trajectory.PlotTrajectoryParams",
    "روبوتداتابي_كلي_بلوت_تراجيكتوري_مين": "robotdatapy.cli.plot_trajectory.main",
    "روبوتداتابي_كلي_مسار_طول_مسار_طول_بارامس": "robotdatapy.cli.path_length.PathLengthParams",
    "روبوتداتابي_كلي_مسار_طول_مين": "robotdatapy.cli.path_length.main",
    "روبوتداتابي_كلي_يمج_بيانات_إلى_مب_4_مين": "robotdatapy.cli.img_data_to_mp4.main",
    "روبوتداتابي_كلي_يمج_بيانات_إلى_مب_4_يمج_بيانات_إلى_مب_4_بارامس": "robotdatapy.cli.img_data_to_mp4.ImgDataToMp4Params",
    "روبوتداتابي_يكسيبتيونس_مسج_نوت_فاوند": "robotdatapy.exceptions.MsgNotFound",
    "روبوتداتابي_يكسيبتيونس_نو_بيانات_نير_وقت_استثناء": "robotdatapy.exceptions.NoDataNearTimeException",
}

ROBOTDATAPY_CONSTS = {
    "روبوتداتابي_بيانات_بوس_بيانات_TF_TIME_RANGE_مارجين_S": "robotdatapy.data.pose_data.TF_TIME_RANGE_MARGIN_S",
    "روبوتداتابي_بيانات_بوينتكلاود_بيانات_DUMMY_FIELD_بريفيكس": "robotdatapy.data.pointcloud_data.DUMMY_FIELD_PREFIX",
}

IMPORT_MODULES = ['robotdatapy', 'robotdatapy.bag_reader', 'robotdatapy.camera', 'robotdatapy.cli.img_data_to_mp4', 'robotdatapy.cli.path_length', 'robotdatapy.cli.plot_trajectory', 'robotdatapy.data.array_data', 'robotdatapy.data.general_data', 'robotdatapy.data.gps_data', 'robotdatapy.data.img_data', 'robotdatapy.data.odom_data', 'robotdatapy.data.pointcloud_data', 'robotdatapy.data.pose_data', 'robotdatapy.data.robot_data', 'robotdatapy.data.vel_data', 'robotdatapy.data_fusion', 'robotdatapy.exceptions', 'robotdatapy.geometry', 'robotdatapy.ros_msg_convert', 'robotdatapy.transform']
IMPORT_CHECK = r"(?<![\w.])(?:robotdatapy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROBOTDATAPY_HELP = [
    "# robotdatapy - مكتبة robotdatapy للغة APL",
]

_ROBOTDATAPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _robotdatapy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROBOTDATAPY_CONSTS:
        return ROBOTDATAPY_CONSTS[word]
    if word in ROBOTDATAPY_FUNCS:
        return ROBOTDATAPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROBOTDATAPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROBOTDATAPY_TOKEN.sub(_robotdatapy_replace, text)
