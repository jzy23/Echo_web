import embodiedRobotPoster from "../assets/cases/embodied-robot.jpg";
import extraterrestrialPoster from "../assets/cases/extraterrestrial-vehicle.jpg";
import trackedPoster from "../assets/cases/tracked-vehicle.jpg";

export const vehicleCases = [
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
