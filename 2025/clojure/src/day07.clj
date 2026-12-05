(ns day07
  (:require [clojure.string :as str])
  (:require [clojure.set :as set]))

(defn parse [input]
  (let [[start & lines] (str/split-lines input)]
    [(vec lines) (str/index-of start "S") (count lines)]))

(def sample (parse ".......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
..............."))
(def input (parse (slurp "../input/day07.txt")))

(defn step-point [grid [x y]]
  (if (= \^ (get-in grid [x y]))
    [1 #{[(inc x) (inc y)] [(inc x) (dec y)]}]
    [0 #{[(inc x) y]}]))

(defn step [grid [total points]]
  (let [stepped         (map (partial step-point grid) points)
        [counts points] (apply map vector stepped)
        total           (+ total (apply + counts))
        points          (apply set/union points)]
    [total points]))

(defn part1 [[grid start endx]]
  (first (nth (iterate (partial step grid) [0 #{[1 start]}]) endx)))

(part1 sample)
(println (part1 input))

;; Part 2 - dynamic programming

(def go2
  (memoize
    (fn [grid endy [x y]]
      (case (get-in grid [x y] nil)
        nil 1
        \^  (+
              (go2 grid endy [(inc x) (dec y)])
              (go2 grid endy [(inc x) (inc y)]))
        (go2 grid endy [(inc x) y])
        ))))

(defn part2 [[grid start endx]]
  (go2 grid endx [1 start]))

(part2 sample)
(println (part2 input))


