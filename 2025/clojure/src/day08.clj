(ns day08
  (:require
    [clojure.string :as str]
    [clojure.set :as set]
    [clojure.data.priority-map :refer [priority-map]]
    [jordanlewis.data.union-find :as uf]))

(defn parse-line [line]
  (mapv parse-long(str/split line #",")))

(parse-line "57,618,57")

(defn parse [input]
  (let [lines (str/split-lines (str/trim input))]
    (into #{} (map parse-line lines))))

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
(def input (parse (slurp "input/day08.txt")))

(defn get-pairs [s]
  (into #{}
    (for [a     s
          b     s
          :when (not= a b)]
      #{a b})))

(defn euclidean2 [p1 p2]
  (->>
    (map - p1 p2)
    (map (fn [x] (* x x)))
    (apply +)))

(euclidean2 [1 2 3] [4 5 7])

(defn compute-distances
  "Compute all of the pairwise distances between points and store them in a priority map."
  [points]
  (let [pairs (get-pairs points)]
    (reduce (fn [pm pair]
              (assoc pm pair (apply euclidean2 pair)))
      (priority-map)
      pairs)))

;; The actual computation happens as merges in an union find 

(apply uf/union-find sample)

(defn part1 [points connections]
  (let [distances (compute-distances points)
        u         (apply uf/union-find points)
        u         (->>
                    distances
                    (take connections)
                    (map first)
                    (reduce (fn [uf pair] (apply uf/union uf pair)) u)
                    )]
    
    (->>
      points
      (group-by u)
      vals
      (map count)
      (sort >)
      (take 3)
      (apply *))))

(println (part1 input 1000))

(defn part2 [points]
  (let [distances (compute-distances points)
        u         (apply uf/union-find points)]
    (->>
      distances
      (map first)
      (reduce
        (fn [uf pair]
          (let [uf' (apply uf/union uf pair)]
            ;; (println (count uf'))
            (if (= 1 (count uf'))
              (reduced (apply * (map first pair)))
              uf')))
        u)
      )))

(part2 sample)
(println (part2 input))
