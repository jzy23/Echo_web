import embodiedRobotPoster from "../assets/cases/embodied-robot.jpg";
import extraterrestrialPoster from "../assets/cases/extraterrestrial-vehicle.jpg";
import trackedPoster from "../assets/cases/tracked-vehicle.jpg";

export const vehicleCases = [
  {
    title: "跑车双移线工况仿真",
    object: "跑车",
    target: "从车辆参数配置、求解计算到双移线运动回放，观察前轮转向与回正。",
    type: "乘用车动力学",
    video: "/media/cases/sports-car-dlc.mp4",
    poster: "/media/cases/sports-car-dlc.jpg",
    duration: "00:42",
  },
  {
    title: "SUV 鱼钩转向与车身姿态回放",
    object: "SUV",
    target: "展示车辆参数、求解与鱼钩转向回放，观察急转向中的车身姿态。",
    type: "乘用车动力学",
    video: "/media/cases/suv-fishhook.mp4",
    poster: "/media/cases/suv-fishhook.jpg",
    duration: "00:36",
  },
  {
    title: "铰接客车 90° 转弯动力学仿真",
    object: "铰接客车",
    target: "展示主车与后车连接参数、求解及转弯回放，观察前后车身与车轮运动。",
    type: "商用车动力学",
    video: "/media/cases/articulated-bus-turn.mp4",
    poster: "/media/cases/articulated-bus-turn.jpg",
    duration: "00:46",
  },
  {
    title: "履带车崎岖地形动力学仿真",
    object: "履带车辆",
    target: "崎岖地形运动仿真与结果查看",
    type: "特种车辆动力学",
    video: "/media/tracked-vehicle.mp4",
    poster: trackedPoster,
  },
  {
    title: "火星车地形动力学仿真",
    object: "六轮火星车",
    target: "非结构地形运动仿真与结果查看",
    type: "地外车辆动力学",
    video: "/media/extraterrestrial-vehicle.mp4",
    poster: extraterrestrialPoster,
  },
  {
    title: "具身机器人联合仿真结果回放",
    object: "人形机器人",
    target: "控制算法与多体模型联合仿真",
    type: "控制—多体联合仿真",
    video: "/media/embodied-robot.mp4",
    poster: embodiedRobotPoster,
    extension: true,
  },
];

export const scenarioCases = [
  {
    title: "城市街区场景编辑与保存",
    object: "城市街区路网与建筑",
    target: "加载街区、定位建筑并调整高度与缩放，保存后重新打开核对编辑结果。",
    type: "道路与场景编辑",
    video: "/media/cases/scene-editing.mp4",
    poster: "/media/cases/scene-editing.jpg",
    duration: "00:52",
  },
  {
    title: "OpenDRIVE 路网与三维交通场景联动",
    object: "OpenDRIVE 路网、高程图与三维环境",
    target: "展示路网与三维场景加载、交通运行及地图跟随和主车驾驶视角。",
    type: "道路与交通场景仿真",
    video: "/media/cases/opendrive-scene.mp4",
    poster: "/media/cases/opendrive-scene.jpg",
    duration: "00:34",
  },
];

export const structureCases = [
  {
    title: "白车身正面碰撞：弹塑性与自接触演示",
    object: "白车身",
    target: "展示研究副本中的碰撞变形、位移着色、塑性耗能与自接触统计及曲线。",
    type: "结构与接触仿真",
    video: "/media/cases/body-impact.mp4",
    poster: "/media/cases/body-impact.jpg",
    duration: "00:20",
  },
];
