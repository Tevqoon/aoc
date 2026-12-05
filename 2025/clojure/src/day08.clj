(ns day08
  (:require
    [clojure.string :as str]
    [clojure.data.priority-map :refer [priority-map]]
    [jordanlewis.data.union-find :as uf]))

(defn get-pairs [s]
  (let [v (vec s)]
    (for [i (range (count v))
          j (range (inc i) (count v))]
      #{(v i) (v j)})))

(defn euclidean2 [p1 p2]
  (->>
    (map - p1 p2)
    (map #(* % %))
    (apply +)))

(defn compute-distances
  "Compute all of the pairwise distances between points, sorted."
  [points]
  (let [pairs (get-pairs points)]
    (->>
      (reduce (fn [pm pair] (assoc pm pair (apply euclidean2 pair)))
        (priority-map)
        pairs)
      (map first))))

(defn parse [input]
  (let [points
        (->>
          input
          str/trim
          str/split-lines
          (map (fn [line] (mapv parse-long (str/split line #",")))))
        distances (compute-distances points)]
    [points distances]))

(def sample (parse "162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689"))
(def input (parse (slurp "../input/day08.txt")))

(defn part1 [[points distances] n]
  (let [u (reduce (partial apply uf/union)
            (apply uf/union-find points)
            (take n distances))]
    
    (->>
      points
      (group-by u)
      vals
      (map count)
      (sort >)
      (take 3)
      (apply *))))

(println (part1 input 1000))

(defn part2 [[points distances]]
  (reduce
    (fn [uf pair]
      (let [uf' (apply uf/union uf pair)]
        (if (= 1 (count uf'))
          (reduced (apply * (map first pair)))
          uf')))
    (apply uf/union-find points)
    distances))

(part2 sample)
(println (part2 input))
