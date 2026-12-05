(ns day12
  (:require [clojure.string :as str]))

;; Yolo and just count the empty spaces

(defn parse-shape [line]
  (let [[shape reqs] (str/split line #":")
        [s1 s2]      (map parse-long (str/split shape #"x"))
        reqs         (map parse-long (str/split (str/trim reqs) #" "))
        ]
    [(* s1 s2) reqs]))

(parse-shape "43x42: 44 37 44 44 65 49")

(defn parse [input]
(let [trimmed (str/trim input)
      blocks  (str/split trimmed #"\n\n")
      things  (pop blocks)
      things  (map (fn [x] (count (filter (partial = \#) x))) things)
      lines   (map parse-shape (str/split-lines (peek blocks)))
      ]
  [things lines]))

(def input (parse (slurp "../input/day12.txt")))
input

(defn check-line [things [area reqs]]
  (>= area (apply + (map * things reqs))))

(defn part1 [[things lines]]
  (->>
    lines
    (filter (partial check-line things))
    count))

(part1 input)
